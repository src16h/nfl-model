"""
Game-line calibration by probability bucket (Dec 8 2026, weekly review step 5): for every graded game pick (lean or
play) in NHL, NBA, CFB and Soccer history, the model's chance on the picked side vs how often it hit, by 5-point
bucket, with the book's and Pinnacle's ("sharp") chance on the same picks beside it. A model whose buckets hit below
what it said, while the sharp chance is on target, is overconfident against the market.

    python tools/game_calibration.py

Each game counts once (its last saved pick before the start). Pushes and half results are left out.
"""
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


def _load(p):
    try:
        return json.loads(Path(p).read_text())
    except Exception:  # noqa: BLE001
        return None


def picks(sport):
    d = ROOT / "docs" / sport / "data"
    res = _load(d / "results.json") or {}
    last = {}
    for f in sorted((d / "history").glob("*.json")):
        for g in (_load(f) or {}).get("games", []):
            if str(g.get("game_id")) in res and g.get("picks"):
                last[str(g["game_id"])] = g
    if sport == "soccer":
        import run_soccer as R
        grade = lambda k, pk, g, r: R.grade(k, pk, g, r["hg"], r["ag"])[0]
    else:
        R = __import__(f"run_{sport}")
        grade = lambda k, pk, g, r: R.grade_pick(k, pk, g, r)[0]
    out = []
    for gid, g in last.items():
        r = res[gid]
        for kind, pk in g["picks"].items():
            if not isinstance(pk, dict) or pk.get("model") is None or pk.get("side") is None:
                continue
            if sport == "soccer" and kind in ("btts", "dnb"):
                continue
            if pk.get("line") is None and kind not in ("ml", "1x2"):
                continue
            try:
                rr = grade(kind, pk, g, r)
            except Exception:  # noqa: BLE001
                continue
            if rr not in ("W", "L"):
                continue
            out.append({"kind": kind, "p": pk["model"] / 100, "book": (pk.get("book") or 0) / 100 or None,
                        "sharp": (pk.get("sharp") or 0) / 100 or None, "hit": rr == "W", "play": bool(pk.get("play"))})
    return out


def row(name, R):
    n = len(R)
    if not n:
        return None
    s = sum(r["p"] for r in R) / n
    h = sum(r["hit"] for r in R) / n
    z = (h - s) / math.sqrt(max(s * (1 - s), 1e-9) / n)
    sh = [r for r in R if r["sharp"]]
    shs = f", sharp said {100 * sum(r['sharp'] for r in sh) / len(sh):.1f} on {len(sh)}" if sh else ""
    return f"{name}: n={n} said {100 * s:.1f} hit {100 * h:.1f} gap {100 * (h - s):+.1f} z {z:+.2f}{shs}"


def main():
    for sport in ("nhl", "nba", "cfb", "soccer"):
        P = picks(sport)
        print(f"\n#### {sport}: {len(P)} graded picks")
        for kind in sorted({p["kind"] for p in P}):
            K = [p for p in P if p["kind"] == kind]
            print(" ", row(kind, K))
            for lo in range(0, 100, 5):
                B = [p for p in K if lo <= 100 * p["p"] < lo + 5]
                if len(B) >= 15:
                    print("     ", row(f"{lo}-{lo + 5}%", B))
            big = [p for p in K if p["sharp"] and p["p"] - p["sharp"] >= 0.05]
            if big:
                print("     ", row("model 5+ points above Pinnacle", big))


if __name__ == "__main__":
    main()
