"""
NFL receptions alt legs, walk-forward (Dec 8 2026): does moving the receptions range toward Hard Rock's main line
(as ALT_BOOK_ANCHOR does for yardage) predict alt legs better out of sample? Same pieces as production: the leg
calibration is refit each week on earlier weeks only, in altcal.fit's form (raw ge ladder, 0.55-0.97, weight
n / (n + ALT_CAL_K)); the anchor moves the line by share * (book main - model median) and the chance is read with
tracker._p_over (whole catches, as the build's shifted sims). Lines: altcal.ladder (posted rungs and every step).

    python tools/alt_rec_anchor_check.py
"""
import glob, json, sys
sys.path.insert(0, ".")
import numpy as np
from scipy.optimize import minimize
from nflmodel import altcal, config as C
from nflmodel.tracker import _p_over

res = json.load(open("docs/data/results.json")); cols = res["cols"]
mains = {}
for v in json.load(open("docs/data/props_log.json"))["props"].values():
    if v.get("line") not in (None, ""):
        mains[(v["game_id"], v["pid"], v["stat"])] = float(v["line"])
PG = []   # (week, pos, m, actual, book main or None)
for f in sorted(glob.glob("docs/data/history/2026_week*.json")):
    d = json.load(open(f)); wk = int(d["week"])
    for p in d["players"]:
        m = (p.get("markets") or {}).get("rec"); pl = res["players"].get(p["game_id"])
        if p.get("pos") not in ("RB", "WR", "TE") or not m or "ge" not in m or not pl or p["pid"] not in pl:
            continue
        PG.append((wk, p["pos"], m, dict(zip(cols, pl[p["pid"]]))["rec"], mains.get((p["game_id"], p["pid"], "rec"))))
lg = lambda p: np.log(np.clip(p, 1e-4, 1 - 1e-4) / (1 - np.clip(p, 1e-4, 1 - 1e-4)))


def fit(before, side):
    xs, ys, n = [], [], 0
    for wk, pos, m, a, bm in PG:
        if wk >= before or (m.get("med") or 0) < C.ALT_MIN_MAIN["rec"]:
            continue
        n += 1; ge = m["ge"]
        for k in range(1, len(ge)):
            pp, hh = (ge[k] / 100, a >= k) if side == "Over" else (1 - ge[k] / 100, a < k)
            if 0.55 <= pp <= 0.97:
                xs.append(pp); ys.append(hh)
    x, y = lg(np.array(xs)), np.array(ys, float)
    nll = lambda w: -np.mean(y * np.log(np.clip(1 / (1 + np.exp(-(w[0] + w[1] * x))), 1e-6, 1 - 1e-6)) + (1 - y) * np.log(np.clip(1 - 1 / (1 + np.exp(-(w[0] + w[1] * x))), 1e-6, 1 - 1e-6))) + 0.002 * (w[0] ** 2 + (w[1] - 1) ** 2)
    a_, b_ = minimize(nll, [0.0, 1.0]).x
    return a_, b_, n / (n + C.ALT_CAL_K)


def adj(c, p):
    a, b, w = c; x = float(lg(p))
    return float(1 / (1 + np.exp(-((1 - w) * x + w * (a + b * x)))))


weeks = sorted({r[0] for r in PG})
SHARES = (0.0, 0.25, 0.5, 0.75)
for side in ("Over",):      # Hard Rock's alt ladders are Over only (config.ALT_UNDER_LEGS); Under legs aren't built
    print(f"\n== receptions {side} alt-down rungs (altcal.ladder, posted)")
    rows = []     # (week, {share: calibrated chance}, hit)
    for wk in weeks:
        if len([w for w in weeks if w < wk]) < 3:
            continue
        c = fit(wk, side)
        for w_, pos, m, a, bm in PG:
            if w_ != wk or bm is None or bm < C.ALT_MIN_MAIN["rec"]:
                continue
            for L in altcal.ladder("rec", bm, side, posted=True):
                ps = {}
                for share in SHARES:
                    po = _p_over(m, L - share * (bm - float(m.get("med") or bm)))
                    ps[share] = min(max(adj(c, po if side == "Over" else 1 - po), 1e-4), 1 - 1e-4)
                rows.append((wk, ps, float(a > L if side == "Over" else a < L)))
    ll = lambda R, sh: float(-np.mean([h * np.log(p[sh]) + (1 - h) * np.log(1 - p[sh]) for _, p, h in R]))
    print(f"  same {len(rows)} lines for every share (all rungs, any chance), log loss:")
    for sh in SHARES:
        byw = {w: ll([r for r in rows if r[0] == w], sh) for w in sorted({r[0] for r in rows})}
        base = {w: ll([r for r in rows if r[0] == w], 0.0) for w in byw}
        elig = [(p[sh], h) for _, p, h in rows if C.ALT_LEG_RANGE[0] <= p[sh] <= C.ALT_LEG_RANGE[1]]
        e = np.array(elig)
        print(f"  share {sh}: {ll(rows, sh):.4f}; better than 0 in {sum(byw[w] < base[w] - 1e-9 for w in byw)} of {len(byw)} weeks | "
              + ", ".join(f"wk{w} {x:.4f}" for w, x in byw.items())
              + f" | eligible 70-92%: {len(e)} said {100*e[:,0].mean():.1f} hit {100*e[:,1].mean():.1f}")
