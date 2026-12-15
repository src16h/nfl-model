"""NBA chance to play for players not on the injury report (Dec 15 2026)."""
import numpy as np

from nbamodel import props as P


def _p(pid, mins, in5=5, last=True, status=None, avail=1.0):
    return {"pid": pid, "name": f"Player {pid}", "exp_min": mins, "start_rate": float(mins >= 28), "avail": avail, "status": status,
            "in5": in5, "of5": 5, "in_last": last, "r_pts": 0.5, "r_reb": 0.2, "r_ast": 0.12, "r_fg3m": 0.05}


def test_regular_plays_bench_player_may_not():
    a, b = P.set_dress([_p("1", 34.0), _p("2", 7.0, in5=0, last=False)])
    assert a["dress"] > 0.98 and b["dress"] < 0.35


def test_posted_line_and_report_are_left_alone():
    a, b = P.set_dress([_p("1", 7.0, in5=0, last=False), _p("2", 20.0, in5=0, last=False, status="Day-To-Day", avail=0.68)],
                       {P.norm_name("Player 1")})
    assert a["dress"] == 1.0 and b["dress"] == 1.0


def test_minutes_go_to_those_who_play():
    n = 4000
    sim = {"FH": np.full(n, 115.0), "FA": np.full(n, 112.0)}
    reg = [_p(str(i), 30.0) for i in range(6)]
    bench = [_p(str(10 + i), 15.0, in5=1, last=False) for i in range(5)]
    sure = P.team_players(sim, "H", reg + bench, 115.0, np.random.default_rng(1))
    dress = P.team_players(sim, "H", P.set_dress(reg + bench), 115.0, np.random.default_rng(1))
    assert dress["0"]["pts"].mean() > sure["0"]["pts"].mean() + 1


def test_injury_words():
    inj = {"AAA": [{"name": "Player 1", "status": "Suspension"}]}
    import pandas as pd
    t = pd.DataFrame([{**_p("1", 30.0), "team": "AAA", "last": pd.Timestamp("2026-12-01", tz="UTC")}]).drop(columns=["avail", "status"])
    assert P.roster(t, "AAA", None, inj)[0]["avail"] == 0.0
