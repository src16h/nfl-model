"""
Alt-line leg calibration for the alt-line parlays.

Checked Oct 18 2026 on every graded player (week 5): the sims' lower tails are too
thin for yardage. Players clear "alt down" yardage lines less often than the model
says (RB rushing: model 83%, real 70%; TE yards 83% vs 69%; WR yards 83% vs 78%;
QB yards 83% vs 78%), while catches hold up (82% vs 83%). Duds, early exits and
game script happen more than the sims allow.

Each run refits, per leg type, a curve from the model's chance to the real hit rate,
using every graded week in history. The correction fades in with the sample:
weight = player-games / (player-games + ALT_CAL_K), so it starts weak and grows.
"""
import json
import logging
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

from . import config as C
from .util import norm_name

log = logging.getLogger("nflmodel")
STATS = {"QB": ["pass_yds", "pass_cmp", "pass_att"], "RB": ["rush_yds", "rec"], "WR": ["rec_yds", "rec"], "TE": ["rec_yds", "rec"]}
# Under legs ("alt up", Oct 26 2026): in weeks 5-7 receptions Unders hit 92% when the raw model said 81%, and
# completions / attempts / carries Unders 80-84% vs 74-78%. The sims give catches and volume too much upside.
USTATS = {"QB": ["pass_cmp", "pass_att"], "RB": ["rec", "carries"], "WR": ["rec"], "TE": ["rec"]}
_CACHE = {}
PLAYED = set()     # (game_id, normalized name) with an offensive snap; set by run_weekly from snap counts


def group(pos, stat, side="Over"):
    g = "rec" if stat == "rec" else f"{pos}_{stat}"
    return g if side == "Over" else "U_" + g


def _logit(p):
    p = np.clip(p, 1e-4, 1 - 1e-4)
    return np.log(p / (1 - p))


def fit(hist_dir, results_path, season):
    """Returns {group: (a, b, weight, player_games)}."""
    key = (str(hist_dir), str(results_path), season)
    if key in _CACHE:
        return _CACHE[key]
    out = {}
    try:
        res = json.loads(Path(results_path).read_text())
        cols = res["cols"]
        rows, pgs = {}, {}
        for f in sorted(Path(hist_dir).glob(f"{season}_week*.json")):
            for p in json.loads(f.read_text()).get("players", []):
                mk = p.get("markets")
                pl = (res.get("players") or {}).get(p.get("game_id"))
                if not mk or not pl:
                    continue
                if p.get("pid") in pl:
                    act = dict(zip(cols, pl[p["pid"]]))
                elif (p.get("game_id"), norm_name(p.get("name"))) in PLAYED:
                    act = {c: 0.0 for c in cols}              # played, no touch: books grade the leg a loss
                else:
                    continue                                  # did not play: books void the leg
                for side, table in (("Over", STATS), ("Under", USTATS)):
                    for st in table.get(p.get("pos"), []):
                        m = mk.get(st)
                        if not m or st not in act or (m.get("med") or 0) < C.ALT_MIN_MAIN[st]:
                            continue
                        g = group(p["pos"], st, side)
                        pgs[g] = pgs.get(g, 0) + 1
                        if "q" in m:
                            q = np.asarray(m["q"], float)
                            lv = 1 - np.arange(1, len(q) + 1) / (len(q) + 1)          # chance of finishing above q[i]
                            pts = ([(lv[i], act[st] > q[i]) for i in range(len(q))] if side == "Over" else
                                   [(1 - lv[i], act[st] < q[i]) for i in range(len(q))])
                        else:
                            ge = m.get("ge") or []                                  # ge[k]: chance of k or more
                            pts = ([(ge[k] / 100, act[st] >= k) for k in range(1, len(ge))] if side == "Over" else
                                   [(1 - ge[k] / 100, act[st] < k) for k in range(1, len(ge))])
                        rows.setdefault(g, []).extend((pp, hh) for pp, hh in pts if 0.55 <= pp <= 0.97)
        for g, v in rows.items():
            v = np.asarray(v, float)
            x, y = _logit(v[:, 0]), v[:, 1]

            def nll(w):
                p = np.clip(1 / (1 + np.exp(-(w[0] + w[1] * x))), 1e-6, 1 - 1e-6)
                return -np.mean(y * np.log(p) + (1 - y) * np.log(1 - p)) + 0.002 * (w[0] ** 2 + (w[1] - 1) ** 2)
            a, b = minimize(nll, [0.0, 1.0]).x
            n = pgs.get(g, 0)
            out[g] = (float(a), float(b), n / (n + C.ALT_CAL_K), n)
        log.info("alt leg calibration: " + ", ".join(f"{g} a={a:.2f} b={b:.2f} w={w:.2f} n={n}" for g, (a, b, w, n) in sorted(out.items())))
    except Exception as e:  # noqa: BLE001
        log.warning(f"alt leg calibration skipped: {e}")
        out = {}
    _CACHE[key] = out
    return out


def adjust(cal, pos, stat, p, side="Over"):
    """Model chance -> calibrated chance for one alt leg (Over: alt down, Under: alt up)."""
    c = cal.get(group(pos, stat, side))
    if not c:
        return p
    a, b, w, _ = c
    x = float(_logit(p))
    return float(1 / (1 + np.exp(-((1 - w) * x + w * (a + b * x)))))


# ---------------------------------------------------------------------------------------------------
# Leg-type gate (Oct 26 2026). Checked on 870 alt-down lines in weeks 5-7 (calibration fit on earlier
# weeks only): catches and WR receiving yards hit about as often as the calibrated model said, while
# RB rushing (63% vs 81%), QB passing (72% vs 79%) and TE receiving yards (70% vs 78%) kept missing,
# every single week, and no ranking could pick out the safe ones. A replay of weeks 5-7: tickets built
# only from the types that hold up hit 60% vs 31% for the old mix.
#
# type_table grades every eligible alt-down line each week (the book's main line minus 1 to N steps,
# calibrated chance 70-92%), whether or not it made a ticket, so an excluded type keeps a record and
# comes back on its own once it holds up again.
# ---------------------------------------------------------------------------------------------------
_TT = {}


def type_table(hist_dir, results_path, props_log_path, season, cal):
    """{group: {"n", "model", "actual", "weeks": {wk: [n, model, actual]}}} over recent graded weeks."""
    key = (str(hist_dir), season)
    if key in _TT:
        return _TT[key]
    from .tracker import _p_over
    out = {}
    try:
        res = json.loads(Path(results_path).read_text())
        cols = res["cols"]
        mains = {}
        try:
            for v in json.loads(Path(props_log_path).read_text()).get("props", {}).values():
                if v.get("line") not in (None, ""):
                    mains[(v.get("game_id"), v.get("pid"), v.get("stat"))] = float(v["line"])
        except Exception:  # noqa: BLE001
            pass
        # Dec 1 2026: the last ALT_TYPE_WEEKS weeks that HAVE graded book lines. Weeks without a props pull (Nov 21-30,
        # credits) used to fill the window, so the gate's sample shrank below ALT_TYPE_MIN_N and every leg type was let
        # back on (allowed() lets a thin type through): with week 13's file in, QB passing yards Over (54% vs 75% said in
        # week 11) would have come back on for week 14.
        files = sorted(Path(hist_dir).glob(f"{season}_week*.json"), key=lambda f: int(f.stem.split("week")[-1]))
        rows, used = {}, 0
        for f in reversed(files):
            if used >= C.ALT_TYPE_WEEKS:
                break
            before = sum(len(v) for v in rows.values())
            wk = int(f.stem.split("week")[-1])
            for p in json.loads(f.read_text()).get("players", []):
                mk, pl = p.get("markets"), (res.get("players") or {}).get(p.get("game_id"))
                if not mk or not pl:
                    continue
                if p.get("pid") in pl:
                    act = dict(zip(cols, pl[p["pid"]]))
                elif (p.get("game_id"), norm_name(p.get("name"))) in PLAYED:
                    act = {c: 0.0 for c in cols}
                else:
                    continue
                for side, table in (("Over", STATS), ("Under", USTATS)):
                    for st in table.get(p.get("pos"), []):
                        m = mk.get(st)
                        bm = mains.get((p.get("game_id"), p.get("pid"), st))
                        if not m or st not in act or bm is None or bm < C.ALT_MIN_MAIN[st]:
                            continue
                        # same anchor toward the book's main line as the parlay build (config.ALT_BOOK_ANCHOR, Nov 10 2026)
                        dl = anchor_share(st) * (bm - float(m.get("med") or bm))
                        for L in ladder(st, bm, side, posted=False):     # the gate grades every step (Nov 10 2026)
                            po = _p_over(m, L - dl)
                            pc = adjust(cal, p["pos"], st, po if side == "Over" else 1 - po, side)
                            if C.ALT_LEG_RANGE[0] <= pc <= C.ALT_LEG_RANGE[1]:
                                hit = act[st] > L if side == "Over" else act[st] < L
                                rows.setdefault(group(p["pos"], st, side), []).append((wk, pc, float(hit)))
            used += sum(len(v) for v in rows.values()) > before
        for g, v in rows.items():
            v = np.asarray(v, float)
            weeks = {int(w): [int((v[:, 0] == w).sum()), round(100 * v[v[:, 0] == w, 1].mean(), 1), round(100 * v[v[:, 0] == w, 2].mean(), 1)]
                     for w in sorted(set(v[:, 0]))}
            out[g] = {"n": len(v), "model": round(100 * v[:, 1].mean(), 1), "actual": round(100 * v[:, 2].mean(), 1), "weeks": weeks}
    except Exception as e:  # noqa: BLE001
        log.warning(f"alt leg type table skipped: {e}")
    _TT[key] = out
    return out


def anchor_share(st):
    """How far a yardage leg's simulated range moves toward the book's main line (Nov 10 2026: 0.5; Dec 1 2026: 0.75 for
    passing and rushing yards, config.ALT_BOOK_ANCHOR_BY_STAT)."""
    if st not in C.ALT_ANCHOR_STATS:
        return 0.0
    return float(getattr(C, "ALT_BOOK_ANCHOR_BY_STAT", {}).get(st, C.ALT_BOOK_ANCHOR) or 0.0)


def ladder(st, main, side, deep=1.0, posted=True):
    """Alt lines a book offers around its main line: below it for Overs, above it for Unders.
    deep > 1 reaches further below (ladder-style tickets: books post milestone lines like 25+ or 30+ yards)."""
    main = float(np.floor(main) + 0.5)
    step = C.ALT_STEP[st]
    if not posted:                                  # every step (the leg-type gate grades these: bigger sample)
        if side == "Over":
            return [L for L in (main - k * step for k in range(1, int(C.ALT_MAX_DROP[st] * deep // step) + 1)) if L >= C.ALT_MIN_LINE[st]]
        return [main + k * step for k in range(1, int(C.ALT_MAX_RISE.get(st, 0) // step) + 1)]
    if side != "Over" and not getattr(C, "ALT_UNDER_LEGS", True):
        return []                                   # Hard Rock alt ladders are Over only (Nov 10 2026)
    if st in getattr(C, "ALT_NO_LADDER", ()):
        return []                                   # no alt ladder posted for this stat
    if side == "Over":
        lo = max(C.ALT_MIN_LINE[st], main - C.ALT_MAX_DROP[st] * deep)
        rungs = getattr(C, "ALT_LADDER_RUNGS", {}).get(st)
        if rungs:                                   # the book's fixed milestones below its main line
            return sorted((L for L in rungs if lo <= L < main), reverse=True)
        if st == "rec" and getattr(C, "ALT_REC_FLOOR_HALF", False):
            lo = max(lo, float(np.ceil(main / 2 - 0.5)) + 0.5)
        if st in getattr(C, "ALT_COUNT_MAX_DROP", {}):     # never deeper than Hard Rock's ladder, even for ladder tickets
            lo = max(lo, main - C.ALT_COUNT_MAX_DROP[st])
        out = [main - k * step for k in range(1, int(C.ALT_MAX_DROP[st] * deep // step) + 1)]
        return [L for L in out if L >= lo]
    return [main + k * step for k in range(1, int(C.ALT_MAX_RISE.get(st, 0) // step) + 1)]


def allowed(table, g):
    """A leg type is used unless its recent record clearly misses: enough lines and hitting more than
    ALT_TYPE_MAX_MISS points below the calibrated model."""
    t = table.get(g)
    hold = getattr(C, "ALT_TYPE_HOLD", {}).get(g)
    if hold is not None:
        # held off until weeks after `hold` alone clear the bar (Dec 1 2026: a fix is judged on fresh weeks only, never on
        # the re-graded past it was fitted to): ALT_HOLD_WEEKS weeks, ALT_HOLD_MIN_N lines, within ALT_TYPE_MAX_MISS
        fresh = [v for w, v in ((t or {}).get("weeks") or {}).items() if int(w) > hold]
        n = sum(v[0] for v in fresh)
        if len(fresh) < C.ALT_HOLD_WEEKS or n < C.ALT_HOLD_MIN_N:
            return False
        said = sum(v[0] * v[1] for v in fresh) / n
        hit = sum(v[0] * v[2] for v in fresh) / n
        return hit >= said - C.ALT_TYPE_MAX_MISS
    if not t:
        return True
    if t["n"] < C.ALT_TYPE_MIN_N:
        # Dec 15 2026: a thin record lets a type through unless it already misses by more than luck. Completions Over
        # (65 lines said 77.5, hit 50.8) and attempts Over (37: 75.6 / 51.4) had slid back under ALT_TYPE_MIN_N as old
        # weeks left the window, and read as allowed again.
        s_ = t["model"] / 100
        z = (t["actual"] / 100 - s_) / float(np.sqrt(max(s_ * (1 - s_), 1e-9) / max(t["n"], 1)))
        return not (t["n"] >= C.ALT_TYPE_THIN_N and z <= C.ALT_TYPE_THIN_Z)
    return t["actual"] >= t["model"] - C.ALT_TYPE_MAX_MISS
