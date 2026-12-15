"""
NBA chance-to-play check (Dec 15 2026): replay the graded live nights with the injury report each run had, and compare
the prop chances when everyone who isn't on the report is assumed to play (old) with the learned chance to play
(props.set_dress; players with a posted line count as playing). Scored on the players who played: hit rate at the model's fair line, and log loss / said vs hit at
the book's posted lines and the alt rungs below them.

    python tools/nba_minutes_check.py [split date, default 2026-11-21]

Coefficients printed first are fitted on nights before the split only; the "after" rows are out of sample.
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from nbamodel import config as C  # noqa: E402
from nbamodel import data as D  # noqa: E402
from nbamodel import gamemodel as G  # noqa: E402
from nbamodel import props as P  # noqa: E402
from nbamodel import ratings as R  # noqa: E402
from tools.nba_backtest import prep  # noqa: E402


def fit(X, y, l2=1.0):
    b = np.zeros(X.shape[1])
    for _ in range(50):
        p = 1 / (1 + np.exp(-X @ b))
        pen = np.eye(len(b)) * l2
        pen[0, 0] = 0
        b += np.linalg.solve((X * (p * (1 - p))[:, None]).T @ X + pen, X.T @ (y - p) - pen @ b)
    return b


def nights():
    g, _ = prep()
    games, pg = D.load()
    w = R.walk(g, C.ADJ, start_season=2026)
    w = w[(w["season"] == 2026) & w["p_h"].notna()]
    wi = {str(x["game_id"]): x for _, x in w.iterrows()}
    out = []
    for f in sorted((ROOT / "docs/nba/data/history").glob("*.json")):
        d = json.loads(f.read_text())
        gs = [x for x in d["games"] if str(x["game_id"]) in wi]
        if not gs:
            continue
        asof = min(wi[str(x["game_id"])]["start_dt"] for x in gs)
        tbl, tavg = P.player_table(pg, games, asof)
        lines = {(str(p["game_id"]), str(p["pid"])): p["m"] for p in d["players"]}
        for x in gs:
            gid = str(x["game_id"])
            box = pg[pg["game_id"].astype(str) == gid]
            act = {str(b.pid): b for b in box.itertuples() if not b.dnp and b.min > 0}
            for t in (x["home"], x["away"]):
                inj = {t: [{"pid": None, "name": i["name"], "status": i["status"]} for i in (x.get("injuries") or {}).get(t, [])]}
                last = tbl.loc[tbl["team"] == t, "last"].max()
                out.append({"d": d["date"], "gid": gid, "team": t, "side": "H" if t == wi[gid]["home"] else "A", "w": wi[gid],
                            "pl": P.roster(tbl, t, asof, inj, last), "act": act, "avg": tavg.get(t), "lines": lines})
    return out


def run(split):
    ns = nights()
    rows = [(n["d"], P.dress_x(p), float(p["pid"] in n["act"]), p["exp_min"]) for n in ns for p in n["pl"] if not p["status"]]
    tr = [r for r in rows if r[0] < split]
    b = fit(np.array([r[1] for r in tr]), np.array([r[2] for r in tr]))
    print("fitted before", split, [round(float(v), 3) for v in b], "n", len(tr))
    print("fitted on all", [round(float(v), 3) for v in fit(np.array([r[1] for r in rows]), np.array([r[2] for r in rows]))], "n", len(rows))
    te = [r for r in rows if r[0] >= split]
    p = 1 / (1 + np.exp(-np.array([r[1] for r in te]) @ b))
    y = np.array([r[2] for r in te])
    for lo, hi in ((0, .4), (.4, .6), (.6, .8), (.8, .95), (.95, 1.01)):
        k = (p >= lo) & (p < hi)
        if k.any():
            print(f"   chance to play {lo}-{hi}: n={k.sum()} said {100 * p[k].mean():.1f} played {100 * y[k].mean():.1f}")
    res = []
    for mode in ("old", "new"):
        rng = np.random.default_rng(5)
        sims = {}
        for n in ns:
            if n["gid"] not in sims:
                sims[n["gid"]] = G.simulate(n["w"]["p_h"], n["w"]["p_a"], np.random.default_rng(int(n["gid"]) % 99991), 6000)
            pl = [dict(p, dress=(float(1 / (1 + np.exp(-np.dot(P.dress_x(p), b)))) if mode == "new" and not p["status"]
                                  and not any("book" in m for m in (n["lines"].get((n["gid"], p["pid"])) or {}).values()) else 1.0))
                  for p in n["pl"]]
            if not pl:
                continue
            arr = P.team_players(sims[n["gid"]], n["side"], pl, n["avg"], rng)
            for p in pl:
                a = n["act"].get(p["pid"])
                if a is None or p["avail"] < 0.05:
                    continue
                m = n["lines"].get((n["gid"], p["pid"])) or {}
                for st in C.PROP_STATS:
                    xs = arr[p["pid"]][st][arr[p["pid"]]["play"]]
                    if not len(xs):
                        continue
                    v = a.pts + a.reb + a.ast if st == "pra" else getattr(a, st)
                    fair = P._fair(P._dist(xs, P.MAXK[st]))
                    per = "before" if n["d"] < split else "after"
                    res.append((mode, per, st, "fair", float((xs > fair).mean()), float(v > fair), float(v - np.median(xs))))
                    bk = (m.get(st) or {}).get("book")
                    if bk and bk.get("line") is not None:
                        L = float(bk["line"])
                        res.append((mode, per, st, "book", float((xs > L).mean()), float(v > L), float(v - np.median(xs))))
                        for q in (P.ladder(st, L) if st in C.ALT_LADDER else []):
                            ph = float((xs > q).mean())
                            res.append((mode, per, st, "rung", ph, float(v > q), 0.0))
    df = pd.DataFrame(res, columns="mode per st kind p y miss".split())
    df["ll"] = -(df.y * np.log(df.p.clip(.01, .99)) + (1 - df.y) * np.log(1 - df.p.clip(.01, .99)))
    t = df.groupby(["kind", "st", "per", "mode"]).agg(n=("y", "size"), said=("p", "mean"), hit=("y", "mean"), ll=("ll", "mean"), miss=("miss", "mean"))
    pd.set_option("display.width", 200, "display.max_rows", 200)
    print(t.round(4).to_string())
    e = df[(df.kind == "rung") & df.p.between(*C.ALT_LEG_RANGE)]
    print("eligible alt rungs (70-95%)")
    print(e.groupby(["st", "per", "mode"]).agg(n=("y", "size"), said=("p", "mean"), hit=("y", "mean"), ll=("ll", "mean")).round(4).to_string())


if __name__ == "__main__":
    run(sys.argv[1] if len(sys.argv) > 1 else "2026-11-21")
