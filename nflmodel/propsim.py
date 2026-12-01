"""
Correlated player simulations.

Each simulated game draws:
  - a team passing script and a running script (they pull against each other)
  - how the yards and touches get split among players that day
  - touchdowns, then who scores them
The QB's passing yards are literally the sum of his receivers' yards, so
"QB over + WR1 over" is correlated exactly like real games.
"""
import logging
from pathlib import Path
import numpy as np
import pandas as pd

from . import config as C
from .util import norm_name, fnum

import sys as _sys
_sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import betrules as BR  # noqa: E402

log = logging.getLogger("nflmodel")


def _norm_factor(x):
    return x / x.mean()


def simulate_team(pool: pd.DataFrame, qb_pid, pass_td, rush_td, int_mean,
                  scr_car, scr_yds, seed=0, pass_att=None, shocks=None, scr_td=0.0) -> dict:
    """pool: one row per non-QB-scramble player with mean rec, rec_yds, rec_td,
    carries, rush_yds, rush_td. Returns pid -> {stat: array}."""
    N = C.PLAYER_SIMS
    rng = np.random.default_rng(seed)
    if shocks is not None:                    # passing / rushing scripts shared with the whole game
        s1, s2 = shocks
    else:
        s1 = rng.standard_normal(N)
        s2 = -0.35 * s1 + np.sqrt(1 - 0.35 ** 2) * rng.standard_normal(N)
    Fp = np.exp(0.24 * s1 - 0.24 ** 2 / 2)
    Fr = np.exp(0.30 * s2 - 0.30 ** 2 / 2)
    pids = list(pool["pid"])
    k = len(pids)
    z = np.zeros((N, k))
    rec_yds, rec_n, car_n, rush_yds, rec_td, rush_tdm = z.copy(), z.copy(), z.copy(), z.copy(), z.copy(), z.copy()

    ry = pool["rec_yds"].to_numpy(float)
    if ry.sum() > 0:
        y = ry / ry.sum()
        alpha = np.maximum(y * C.K_REC, 0.02)
        W = rng.dirichlet(alpha, N) if k > 1 else np.ones((N, 1))
        idio = np.exp(0.20 * rng.standard_normal((N, k)) - 0.02)
        rec_yds = ry.sum() * Fp[:, None] * W * idio
        ratio = np.where(y > 0, np.clip(W / np.maximum(y, 1e-9), 0, 4), 0)
        f = Fp[:, None] ** 0.6 * ratio ** 0.7
        f = f / np.maximum(f.mean(axis=0), 1e-9)
        rec_n = rng.poisson(pool["rec"].to_numpy(float) * f)
        tdp = pool["rec_td"].to_numpy(float)
        if tdp.sum() > 0:
            cnt = rng.poisson(pass_td * _norm_factor(Fp ** 1.2))
            rec_td = rng.multinomial(cnt, tdp / tdp.sum())

    rr = pool["rush_yds"].to_numpy(float)
    if rr.sum() > 0:
        r = np.clip(rr, 0, None) / np.clip(rr, 0, None).sum()
        alpha = np.maximum(r * C.K_RUSH, 0.02)
        R = rng.dirichlet(alpha, N) if k > 1 else np.ones((N, 1))
        idio = np.exp(0.25 * rng.standard_normal((N, k)) - 0.03125)
        rush_yds = rr.sum() * Fr[:, None] * R * idio
        ratio = np.where(r > 0, np.clip(R / np.maximum(r, 1e-9), 0, 4), 0)
        f = Fr[:, None] ** 0.5 * ratio ** 0.8
        f = f / np.maximum(f.mean(axis=0), 1e-9)
        car_n = rng.poisson(pool["carries"].to_numpy(float) * f)
        tdr = pool["rush_td"].to_numpy(float)
        if tdr.sum() > 0:
            cnt = rng.poisson(rush_td * _norm_factor(Fr ** 1.2))
            rush_tdm = rng.multinomial(cnt, tdr / tdr.sum())

    # first quarter: each catch lands in Q1 with a fixed chance, and each Q1 catch
    # gets its own yardage draw (checked against 2023-25 games: within ~3 pts at every line)
    q1_n = rng.binomial(rec_n.astype(int), C.Q1_CATCH_SHARE)
    ypc = np.where(rec_n > 0, rec_yds / np.maximum(rec_n, 1), 0.0)
    q1_yds = np.where(q1_n > 0, rng.gamma(np.maximum(q1_n, 1) * C.Q1_YPC_SHAPE,
                                          np.maximum(ypc, 0.5) / C.Q1_YPC_SHAPE), 0.0)

    # longest catch (Nov 9 2026): each receiver's yards are split across his catches with a lognormal weight per
    # catch, and the biggest piece is his longest. Fit on 1,903 QB games (2023-26, given the real catches and yards
    # per receiver): sigma 0.85 (config) matches the real longest-completion over rates within about 2 points at every line.
    long_j = np.zeros((N, k))
    sig = C.CATCH_YDS_SIGMA
    rng_l = np.random.default_rng(np.random.SeedSequence([int(seed) % (2 ** 32), 7919]))   # own stream: other stats stay unchanged
    for j in range(k):
        nj = rec_n[:, j].astype(int)
        m = int(min(nj.max(), C.CATCH_MAX_SPLIT)) if nj.size else 0
        if m <= 0:
            continue
        G = np.exp(sig * rng_l.standard_normal((N, m)))
        G[np.arange(m)[None, :] >= nj[:, None]] = 0.0
        tot = G.sum(axis=1)
        long_j[:, j] = np.where(tot > 0, G.max(axis=1) / np.maximum(tot, 1e-12), 0.0) * np.maximum(rec_yds[:, j], 0.0)

    out = {}
    for j, pid in enumerate(pids):
        out[pid] = {"rec": rec_n[:, j], "rec_yds": rec_yds[:, j], "rec_td": rec_td[:, j], "rec_long": long_j[:, j],
                    "carries": car_n[:, j].astype(float), "rush_yds": rush_yds[:, j], "rush_td": rush_tdm[:, j],
                    "q1_rec": q1_n[:, j].astype(float), "q1_rec_yds": q1_yds[:, j]}

    if qb_pid is not None:
        q = out.setdefault(qb_pid, {s: np.zeros(N) for s in ["rec", "rec_yds", "rec_td", "carries", "rush_yds", "rush_td",
                                                              "q1_rec", "q1_rec_yds", "rec_long"]})
        if scr_car > 0:
            sy = rng.gamma(1.5, max(scr_yds, 0.1) / 1.5, N)
            q["rush_yds"] = q["rush_yds"] + sy
            q["carries"] = q["carries"] + rng.poisson(scr_car, N)
        if scr_td > 0:                                  # scramble TDs (Oct 29 2026)
            q["rush_td"] = q["rush_td"] + rng.poisson(scr_td * _norm_factor(Fr ** 1.2))
        q["pass_yds"] = rec_yds.sum(axis=1)
        q["pass_cmp"] = rec_n.sum(axis=1).astype(float)
        q["pass_long"] = long_j.max(axis=1) if k else np.zeros(N)    # longest completion: the longest catch thrown to anyone
        # QB first quarter: full-game passing yards x a first-quarter share that varies
        # game to game (2022-25: mean 21.8%, beta spread fit on real team-games)
        sh = rng.beta(C.Q1_PASS_SHARE * C.Q1_PASS_KAPPA, (1 - C.Q1_PASS_SHARE) * C.Q1_PASS_KAPPA, N)
        q["q1_pass_yds"] = q["pass_yds"] * sh
        if pass_att is not None:                      # attempts = completions + incompletions
            inc = max(float(pass_att) - float(q["pass_cmp"].mean()), 0.0)
            q["pass_att"] = q["pass_cmp"] + rng.poisson(inc * _norm_factor(Fp ** 0.5))
        q["pass_td"] = rec_td.sum(axis=1).astype(float)
        q["pass_int"] = rng.poisson(int_mean * _norm_factor(np.exp(-0.2 * s1)), N).astype(float)

    for pid, d in out.items():
        pz = d.get("pass_yds", 0) * 0.04 + d.get("pass_td", 0) * 4 - d.get("pass_int", 0) * 2
        d["fpts"] = pz + d["rush_yds"] * 0.1 + d["rush_td"] * 6 + d["rec"] + d["rec_yds"] * 0.1 + d["rec_td"] * 6
        d["tds"] = (d["rush_td"] + d["rec_td"]).astype(float)       # rushing + receiving TDs
        d["anytime_td"] = (d["tds"] >= 1).astype(float)
        d["rush_rec_yds"] = d["rush_yds"] + d["rec_yds"]
    return out


def quantiles(arr):
    return float(np.median(arr)), float(np.percentile(arr, 10)), float(np.percentile(arr, 90))


# ---------------------------------------------------------------------
# Props: compare your sportsbook lines to the simulations
# ---------------------------------------------------------------------
STAT_ALIASES = {
    "pass_yds": "pass_yds", "passing_yards": "pass_yds", "pass_tds": "pass_td", "pass_td": "pass_td",
    "completions": "pass_cmp", "pass_cmp": "pass_cmp", "interceptions": "pass_int", "pass_int": "pass_int",
    "pass_att": "pass_att", "pass_attempts": "pass_att", "attempts": "pass_att",
    "rush_yds": "rush_yds", "rushing_yards": "rush_yds", "carries": "carries", "rush_att": "carries",
    "rec": "rec", "receptions": "rec", "rec_yds": "rec_yds", "receiving_yards": "rec_yds",
    "rush_rec_yds": "rush_rec_yds", "anytime_td": "anytime_td", "fpts": "fpts", "fantasy_points": "fpts",
    "pass_long": "pass_long", "longest_completion": "pass_long", "longest_pass": "pass_long", "long_cmp": "pass_long",
    "tds": "tds", "td2": "tds", "two_plus_td": "tds",
}


def american_to_prob(o):
    try:
        o = float(o)
    except (TypeError, ValueError):
        return None
    if not np.isfinite(o) or o == 0:
        return None
    return 100 / (o + 100) if o > 0 else -o / (-o + 100)


STAT_LABELS = {
    "pass_yds": "Passing yards", "pass_td": "Passing TDs", "pass_cmp": "Completions", "pass_att": "Pass attempts",
    "pass_int": "Interceptions", "rush_yds": "Rushing yards", "carries": "Rush attempts", "rec": "Receptions",
    "rec_yds": "Receiving yards", "rush_rec_yds": "Rush + rec yards", "anytime_td": "Anytime TD",
    "tds": "2+ TDs", "pass_long": "Longest completion",
    "fpts": "Fantasy points",
}


def stat_label(key) -> str:
    k = STAT_ALIASES.get(str(key).strip().lower(), str(key).strip().lower())
    return STAT_LABELS.get(k, str(key).replace("_", " ").capitalize())


def prop_tier(stat, edge_pct, lean):
    """First pass: Play candidate (4-15% gap, allowed prop types), Watch, Too big (15%+).
    evaluate_props then keeps a Play only if it clears the shared bar in betrules.py."""
    if not lean or edge_pct is None:
        return None
    e = abs(float(edge_pct)) / 100
    if e >= C.PROP_WATCH_MAX:
        return "too_big"
    if C.PROP_PLAY_MIN <= e < C.PROP_PLAY_MAX and stat in C.PROP_PLAY_STATS:
        return "play"
    return "watch"


def load_props(path: Path) -> pd.DataFrame:
    try:
        p = pd.read_csv(path, comment="#", skip_blank_lines=True, dtype=str)
        p.columns = [c.strip().lower() for c in p.columns]
        p = p.dropna(subset=["player", "stat"])
        return p
    except Exception as e:  # noqa: BLE001
        log.info(f"no props file read: {e}")
        return pd.DataFrame()


def prop_bias(log_path, with_real=False):
    """How each prop stat has run against the book in graded games (fades in with sample size).
    with_real=True also returns the calibration table (betrules.realization_table): how much of the
    final edge over the book has really shown up, per stat."""
    import json
    try:
        log_ = json.loads(Path(log_path).read_text()).get("props", {})
    except Exception:  # noqa: BLE001
        return ({}, {}) if with_real else {}
    rows = []
    for p in log_.values():
        res = p.get("result") or {}
        if res.get("outcome") not in ("Over", "Under") or p.get("book_over") is None or p.get("stat") in ("anytime_td", "tds"):
            continue
        rows.append((p["stat"], p["book_over"] / 100, res["outcome"] == "Over"))
    bias = BR.bias_table(rows)
    if not with_real:
        return _bias_off(bias)
    real = []
    for p in log_.values():
        res = p.get("result") or {}
        if res.get("outcome") not in ("Over", "Under") or p.get("book_over") is None or p.get("model_over") is None:
            continue
        b = p["book_over"] / 100
        if p.get("pre") is not None:
            f = p["pre"] / 100
        else:      # logged before calibration existed: rebuild the chance the rules acted on (blend + bias nudge)
            f = b + C.PROP_MODEL_WEIGHT * (p["model_over"] / 100 - b)
            f = BR.inv_logit(BR.logit(f) + bias.get(p["stat"], {}).get("shift", 0.0))
        real.append((p["stat"], f, b, res["outcome"] == "Over"))
    return _bias_off(bias), BR.realization_table(real)


def _bias_off(bias):
    """Stats whose learned shift is switched off (config.PROP_BIAS_OFF); the table still shows what it would be."""
    for st in getattr(C, "PROP_BIAS_OFF", ()):
        if st in bias:
            bias[st] = dict(bias[st], learned=bias[st].get("shift"), shift=0.0, off=True)
    return bias


def _td_curve(p1):
    """Calibrated 1+ TD chance: logit(p') = a + b * logit(p). Raises long shots, trims likely scorers."""
    a, b = C.TD_CURVE
    p1 = min(max(p1, 1e-4), 1 - 1e-4)
    return 1 / (1 + np.exp(-(a + b * np.log(p1 / (1 - p1)))))


def td_scale(p, line):
    """TD chances, recalibrated against graded results (Oct 20 2026, C.TD_CURVE). The old flat x1.15 boost raised
    every player, but the model was too low only on long shots (5% said, 9% real) and too high on likely scorers
    (41% said, 34% real). For 2+ TDs: treat TDs as Poisson, calibrate the matching 1+ chance, carry the new rate over."""
    if not (0 < p < 1):
        return p
    if line < 1:                                         # 1+ TD
        return float(_td_curve(p))
    n = int(np.floor(line)) + 1                          # need n or more
    from scipy.stats import poisson
    lo, hi = 1e-6, 10.0
    for _ in range(60):                                  # rate with P(X >= n) = p
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if poisson.sf(n - 1, mid) < p else (lo, mid)
    rate = (lo + hi) / 2
    p1 = 1 - np.exp(-rate)
    new_rate = -np.log(1 - _td_curve(p1))
    return float(poisson.sf(n - 1, new_rate))


def evaluate_props(props: pd.DataFrame, players: list, sims: dict, bias: dict = None, real: dict = None, wx_hold=()) -> dict:
    """wx_hold: game ids with a rough or severe weather flag; passing and receiving Overs there stay off the play list."""
    if not len(props):
        return {"props": [], "pairs": []}
    pending = []
    by_name = {}
    for p in players:
        by_name.setdefault(norm_name(p["name"]), []).append(p)
    out, keep = [], []
    for _, r in props.iterrows():
        stat = STAT_ALIASES.get(str(r["stat"]).strip().lower())
        cands = by_name.get(norm_name(r["player"]), [])
        if "team" in r and isinstance(r.get("team"), str) and r["team"].strip():
            cands = [c for c in cands if c["team"] == r["team"].strip().upper()] or cands
        hint = r.get("game_id")
        if isinstance(hint, str) and hint:              # auto-loaded lines know their game
            cands = [c for c in cands if c["game_id"] == hint] or cands
        clean = lambda v: None if v is None or (isinstance(v, float) and np.isnan(v)) or str(v).strip() == "" else str(v).strip()
        row = {"player": r["player"], "stat": r["stat"], "line": clean(r.get("line")),
               "over_odds": clean(r.get("over_odds")), "under_odds": clean(r.get("under_odds")),
               "source": clean(r.get("source")) or "manual", "book": clean(r.get("book")),
               "pulled": clean(r.get("pulled"))}       # when the book's price was fetched (None for typed-in lines)
        if stat is None or not cands:
            row["error"] = "stat not recognized" if stat is None else "player not in this week's projections"
            out.append(row)
            continue
        p = cands[0]
        arr = sims.get((p["game_id"], p["pid"]), {}).get(stat)
        if arr is None:
            row["error"] = "no simulation for this stat"
            out.append(row)
            continue
        try:
            line = 0.5 if stat == "anytime_td" else float(r.get("line"))
        except (TypeError, ValueError):
            row["error"] = "line missing"
            out.append(row)
            continue
        dec = arr != line
        p_over = float((arr[dec] > line).mean()) if dec.any() else 0.5
        if stat == "anytime_td":                     # 2+ TDs left alone: scaled Over leans hit 11.5% vs book 13.7%
            p_over = td_scale(p_over, line)
        bo, bu = american_to_prob(r.get("over_odds")), american_to_prob(r.get("under_odds"))
        if bo is not None and bu is not None:
            book_over = bo / (bo + bu)
        elif bo is not None:
            book_over = bo
        else:
            book_over = 0.5
        row.update({"team": p["team"], "opp": p["opp"], "pos": p["pos"], "game_id": p["game_id"],
                    "pid": p["pid"], "stat_key": stat,
                    "median": None if stat == "anytime_td" else fnum(np.median(arr), 1), "label": stat_label(stat)})
        out.append(row)
        try:
            co = float(r.get("cons_over")) if r.get("cons_over") not in (None, "") else None
            co = co if co is not None and np.isfinite(co) else None
        except (TypeError, ValueError):
            co = None
        row["cons_over"] = None if co is None else fnum(co * 100, 1)
        row["cons_n"] = int(float(r.get("cons_n") or 0)) if str(r.get("cons_n") or "").replace(".", "").isdigit() else 0
        pending.append((row, arr, line, p_over, book_over, r.get("over_odds"), r.get("under_odds") if bu is not None else None, stat, p))

    # slate-level check (as in the NHL and CFB models): if the model sits above or below the book on almost
    # every prop of a stat, that is a level problem, not 40 separate edges. Remove the median gap per stat.
    lg_ = lambda x: float(np.log(np.clip(x, 0.005, 0.995) / (1 - np.clip(x, 0.005, 0.995))))
    level = {}
    for st in {x[7] for x in pending}:
        if st in ("anytime_td", "tds"):
            continue
        diffs = [lg_(x[3]) - lg_(x[4]) for x in pending if x[7] == st]
        if len(diffs) >= 12:
            level[st] = float(np.median(diffs))
    for row, arr, line, p_over, book_over, oo, uo, stat, p in pending:
        adj = 1 / (1 + np.exp(-(lg_(p_over) - level.get(stat, 0.0))))
        edge = adj - book_over
        side = "Over" if edge >= C.PROP_EDGE else ("Under" if edge <= -C.PROP_EDGE else None)
        if side == "Under" and stat in ("anytime_td", "tds") and uo is None and C.TD_NO_NEEDS_PRICE:
            side = None   # no "No TD" price posted, so there is nothing to bet or grade
        num = lambda o: None if o is None else float(o)
        # side_k: each side keeps only the share of its edge it has delivered (Oct 20 2026: receptions and passing-yard
        # Unders claimed +3 to +4 points and delivered nothing)
        dec = BR.decide_prop(adj, book_over, num(oo), num(uo), stat, bias, weight=C.PROP_MODEL_WEIGHT, real=real,
                             side_k=True) if (side and oo is not None) else None
        tier = prop_tier(stat, edge * 100, side)
        # consensus referee (Oct 20 2026): the other books' no-vig chance at the same line must make this price
        # worth at least PROP_CONS_MIN_EV, with PROP_CONS_MIN_BOOKS books posting it
        cons_ev = None
        if side and row.get("cons_over") is not None and (row.get("cons_n") or 0) >= C.PROP_CONS_MIN_BOOKS:
            price = num(oo) if side == "Over" else num(uo)
            if price is not None:
                pc = row["cons_over"] / 100 if side == "Over" else 1 - row["cons_over"] / 100
                cons_ev = 100 * (pc * (1 + BR.payout(price)) - 1)
        row["cons_ev"] = None if cons_ev is None else fnum(cons_ev, 1)
        if tier in ("play", "watch") and dec is not None:
            capped_ = abs(edge) >= getattr(C, "PROP_EDGE_CAP", {}).get((stat, side), 9.9)
            paused_ = getattr(C, "PROP_PAUSED_TYPES", {}).get((stat, side))
            side_ok = side in getattr(C, "PROP_PLAY_SIDES", ("Over", "Under")) or (stat, side) in getattr(C, "PROP_EXTRA_OK", ())
            if paused_:                                # a paused type is judged on its own side rules (shadow play)
                side_ok = True
            ok = (dec["play"] and stat in C.PROP_PLAY_STATS and side_ok
                  and abs(edge) < C.PROP_WATCH_MAX and dec["side"] == side and not capped_
                  and cons_ev is not None and cons_ev >= C.PROP_CONS_MIN_EV)
            if ok and side == "Over" and stat in C.WX_HOLD_STATS and row.get("game_id") in wx_hold:
                ok = False                             # weather hold (Nov 5 2026): rough-weather passing Overs hit 42% in 2026
                row["wx_hold"] = True
            if ok and paused_:                         # paused type: graded as a shadow play, not a play
                ok = False
                row["shadow"] = paused_
            tier = "play" if ok else "watch"
            # shadow plays (gates.py): would have been a play if a paused type were still on
            if not ok and dec["play"] and abs(edge) < C.PROP_WATCH_MAX and dec["side"] == side and cons_ev is not None \
                    and cons_ev >= C.PROP_CONS_MIN_EV:
                if row.get("shadow"):                  # already a paused type's shadow play (its own gate)
                    pass
                elif stat == "rec" and stat not in C.PROP_PLAY_STATS:
                    row["shadow"] = "nfl_prop_rec"
                elif stat in C.PROP_PLAY_STATS and side not in getattr(C, "PROP_PLAY_SIDES", ("Over", "Under")) \
                        and (stat, side) not in getattr(C, "PROP_EXTRA_OK", ()) and not paused_:
                    row["shadow"] = "nfl_prop_overs"
        elif tier == "play":
            tier = "watch"
        row.update({"model_over": fnum(adj * 100, 1), "model_over_raw": fnum(p_over * 100, 1),
                    "book_over": fnum(book_over * 100, 1), "edge": fnum(edge * 100, 1), "lean": side,
                    "ev": dec["ev"] if dec else None, "tier": tier,
                    "bet_pct": dec["p"] if dec and dec["side"] == side else None,
                    "pre": dec["pre"] if dec else None, "cal_k": dec["k"] if dec else None})
        if tier == "play":
            keep.append((row, (arr > line) if side == "Over" else (arr < line), p["team"]))

    # correlated plays: at most PROP_CAP_TEAM per team per game, best expected return first (same offense's props
    # win and lose together, like NHL points Unders on Oct 19)
    taken, kept = {}, []
    for k_ in sorted(keep, key=lambda t: -(t[0].get("ev") or 0)):
        key = (k_[0]["game_id"], k_[2])
        if taken.get(key, 0) < C.PROP_CAP_TEAM:
            taken[key] = taken.get(key, 0) + 1
            kept.append(k_)
        else:
            k_[0]["tier"] = "watch"
            k_[0]["capped"] = True
    keep = kept

    pairs = []
    for i in range(len(keep)):
        for j in range(i + 1, len(keep)):
            (ra, ha, ta), (rb, hb, tb) = keep[i], keep[j]
            if ta != tb or ra["game_id"] != rb["game_id"]:
                continue
            joint = float((ha & hb).mean())
            indep = float(ha.mean() * hb.mean())
            leg = lambda x: (f"{x['player']} {'anytime TD' if x['lean'] == 'Over' else 'no TD'}"
                             if STAT_ALIASES.get(str(x['stat']).lower()) == "anytime_td"
                             else f"{x['player']} {x['lean']} {x['line']} {stat_label(x['stat']).lower()}")
            pairs.append({"legs": [leg(ra), leg(rb)],
                          "joint": fnum(joint * 100, 1), "if_independent": fnum(indep * 100, 1),
                          "lift": fnum((joint / indep - 1) * 100 if indep > 0 else 0, 0)})
    pairs = [x for x in pairs if (x["lift"] or 0) >= 3]
    pairs.sort(key=lambda x: -(x["lift"] or 0))
    return {"props": out, "pairs": pairs[:10]}



# ---------------------------------------------------------------------
# Same-game parlays: shared game shocks and team points
# ---------------------------------------------------------------------
def _unit(x):
    x = x - x.mean()
    return x / max(x.std(), 1e-9)


def game_shocks(seed, N=None):
    """Passing and rushing scripts for both teams from one simulated game:
    shared pace, each team's efficiency, and playing from behind."""
    N = N or C.PLAYER_SIMS
    r = np.random.default_rng(seed)
    g, qh, qa, e1h, e1a, n2h, n2a, nh, na = r.standard_normal((9, N))
    rr = C.SGP_PASS_RUSH
    e2h = rr * e1h + np.sqrt(1 - rr * rr) * n2h
    e2a = rr * e1a + np.sqrt(1 - rr * rr) * n2a
    s = {"home": (_unit(C.SGP_PACE_PASS * g + C.SGP_OWN_PASS * qh + C.SGP_OPP_PASS * qa + e1h),
                  _unit(C.SGP_PACE_RUSH * g + C.SGP_OWN_RUSH * qh - C.SGP_OPP_RUSH * qa + e2h)),
         "away": (_unit(C.SGP_PACE_PASS * g + C.SGP_OWN_PASS * qa + C.SGP_OPP_PASS * qh + e1a),
                  _unit(C.SGP_PACE_RUSH * g + C.SGP_OWN_RUSH * qa - C.SGP_OPP_RUSH * qh + e2a))}
    return s, {"home": nh, "away": na}


def team_points(team_sims: dict, qb_pid, dist: dict, noise):
    """Team points for each simulated game: a blend of touchdowns, passing and rushing
    yards (weights tuned to real games), mapped onto the team's real-score distribution
    so key numbers like 17, 20 and 24 survive."""
    if not team_sims or not dist or not dist.get("ge"):
        return None
    td = sum(v["rec_td"] + v["rush_td"] for v in team_sims.values())
    ry = sum(v["rush_yds"] for v in team_sims.values())
    py = team_sims[qb_pid]["pass_yds"] if qb_pid in team_sims and "pass_yds" in team_sims[qb_pid] else \
        sum(v["rec_yds"] for v in team_sims.values())
    score = C.SGP_PTS_TD * _unit(td) + C.SGP_PTS_PASS * _unit(py) + C.SGP_PTS_RUSH * _unit(ry) + noise
    ge = np.asarray(dist["ge"], float) / 100                      # P(points >= k)
    cdf = 1 - np.append(ge[1:], 0.0)                              # P(points <= k)
    u = (np.argsort(np.argsort(score)) + 0.5) / len(score)
    return np.searchsorted(cdf, u).astype(float)
