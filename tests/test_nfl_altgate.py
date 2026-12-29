"""NFL alt-leg gate (Dec 1 2026): the window skips weeks without book lines; held types need fresh weeks."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from nflmodel import altcal, config as C  # noqa: E402


def _hist(tmp_path, weeks_with_lines, weeks_without):
    h = tmp_path / "history"
    h.mkdir()
    res = {"cols": ["pass_yds"], "players": {}}
    mains = {}
    for wk in sorted(weeks_with_lines + weeks_without):
        players = []
        for i in range(30):
            gid, pid = f"g{wk}", f"p{i}"
            players.append({"game_id": gid, "pid": pid, "pos": "QB", "name": f"QB {i}",
                            "markets": {"pass_yds": {"med": 230.0, "q": [130 + 200 * k / 48 for k in range(49)]}}})
            res["players"].setdefault(gid, {})[pid] = [150.0 if i % 3 == 0 else 260.0]
            if wk in weeks_with_lines:
                mains[f"{gid}|{pid}"] = {"game_id": gid, "pid": pid, "stat": "pass_yds", "line": 229.5}
        (h / f"2026_week{wk:02d}.json").write_text(json.dumps({"week": wk, "players": players}))
    (tmp_path / "results.json").write_text(json.dumps(res))
    (tmp_path / "props_log.json").write_text(json.dumps({"props": mains}))
    altcal._TT.clear()
    return h, tmp_path / "results.json", tmp_path / "props_log.json"


def test_window_skips_weeks_without_lines(tmp_path):
    h, r, p = _hist(tmp_path, [8, 9, 10, 11], [12, 13])
    t = altcal.type_table(h, r, p, 2026, {})
    weeks = sorted(int(w) for w in t["QB_pass_yds"]["weeks"])
    assert weeks == [8, 9, 10, 11]                       # weeks 12-13 had no props pull: not part of the 4


def test_held_type_needs_fresh_weeks(monkeypatch):
    monkeypatch.setattr(C, "ALT_TYPE_HOLD", {"QB_pass_yds": 13})
    old = {"n": 200, "model": 75.0, "actual": 74.0, "weeks": {8: [50, 75.0, 74.0], 9: [50, 75.0, 74.0], 10: [50, 75.0, 74.0], 11: [50, 75.0, 74.0]}}
    assert altcal.allowed({"QB_pass_yds": old}, "QB_pass_yds") is False         # on target, but only on old weeks
    fresh = {"n": 60, "model": 75.0, "actual": 74.0, "weeks": {14: [20, 75.0, 74.0], 15: [20, 75.0, 74.0], 16: [20, 75.0, 74.0]}}
    assert altcal.allowed({"QB_pass_yds": fresh}, "QB_pass_yds") is True
    bad = {"n": 60, "model": 75.0, "actual": 60.0, "weeks": {14: [20, 75.0, 60.0], 15: [20, 75.0, 60.0], 16: [20, 75.0, 60.0]}}
    assert altcal.allowed({"QB_pass_yds": bad}, "QB_pass_yds") is False
    assert altcal.allowed({}, "WR_rec_yds") is True                                # not held: thin types still pass


def test_count_types_held_without_fresh_lines():
    """Dec 22 2026: completions / attempts Over (lines not pulled since Nov 21) stay off whatever the old window says."""
    thin = {"n": 18, "model": 79.7, "actual": 44.4, "weeks": {11: [18, 79.7, 44.4]}}
    for g in ("QB_pass_cmp", "QB_pass_att"):
        assert altcal.allowed({g: thin}, g) is False
        assert altcal.allowed({}, g) is False                                       # no record at all: still off
    fresh = {"n": 60, "model": 78.0, "actual": 77.0, "weeks": {16: [20, 78.0, 77.0], 17: [20, 78.0, 77.0], 18: [20, 78.0, 77.0]}}
    assert altcal.allowed({"QB_pass_cmp": fresh}, "QB_pass_cmp") is True


def test_anchor_by_stat():
    assert altcal.anchor_share("pass_yds") == 1.0                                  # Dec 29 2026: passing all the way
    assert altcal.anchor_share("rush_yds") == 0.75
    assert altcal.anchor_share("rec_yds") == 0.5
    assert altcal.anchor_share("rec") == 0.5                                       # Dec 8 2026: receptions halfway
    assert altcal.anchor_share("pass_cmp") == 0.0 and altcal.anchor_share("carries") == 0.0


def test_thin_type_that_clearly_misses_stays_off():
    """Dec 15 2026: completions / attempts Over read as allowed once old weeks left the window."""
    assert altcal.allowed({"QB_pass_cmp": {"n": 65, "model": 77.5, "actual": 50.8}}, "QB_pass_cmp") is False
    assert altcal.allowed({"QB_pass_att": {"n": 37, "model": 75.6, "actual": 51.4}}, "QB_pass_att") is False
    assert altcal.allowed({"TE_rec_yds": {"n": 70, "model": 75.9, "actual": 71.4}}, "TE_rec_yds") is True      # within luck
    assert altcal.allowed({"TE_rec_yds": {"n": 12, "model": 75.6, "actual": 41.7}}, "TE_rec_yds") is True       # too few to say
    # (Dec 22 2026: QB_pass_att is now held, so the thin-record case is checked on a type that isn't)


def test_anchor_full_puts_the_median_on_the_main():
    """Dec 29 2026: at 1.0 a QB's simulated range is centred on Hard Rock's main line, whatever the model's median."""
    import numpy as np
    arr = np.array([180.0, 220.0, 231.0, 260.0, 300.0])                  # model median 231 (DeVito week 16: main 189.5)
    book = 189.5
    moved = arr + altcal.anchor_share("pass_yds") * (book - float(np.median(arr)))
    assert abs(float(np.median(moved)) - book) < 1e-9
