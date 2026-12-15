"""NBA model settings."""
import os

SEASON = None                    # season start year (2026 = 2026-27). None = guess from today
N_SIMS = 20000

# team ratings (ratings.py)
DECAY = 0.99                     # each older day counts 1% less (half-life about 69 days); tuned Oct 30 2026
PREV_SEASON_WEIGHT = 0.3         # last season's games count half on top of the decay
PLAYOFF_WEIGHT = 0.7
RIDGE = 3.0                      # pulls each team's offense and defense toward average (in game-weights)
FORM_N = 10                      # team games that set a player's usual minutes and value
ROT_MIN = 14.0                   # regular rotation: at least this many minutes a game...
ROT_APPS = 4                     # ...and at least this many of the last FORM_N games
VAL_REPL = 0.22                  # replacement-level game score per minute
VAL_PRIOR_MIN = 60.0             # minutes of replacement-level play mixed into each player's value
ADJ = {"b2b": 0.972, "loss_own": 0.1883, "loss_opp": 0.1104}   # filled from past seasons by tools/nba_backtest.py

# game sim (gamemodel.py)
MARGIN_SD = 13.5                 # around the model's number; the market's misses run 14.1 (some of that is its own error)
TOTAL_SD = 17.8
MT_CORR = 0.0
OT_PTS = 11.0                    # both teams in an overtime period
# Odds API (props, alt lines, Pinnacle). Without a key: ESPN's free DraftKings lines
ODDS_BOOKS = ["hardrockbet", "draftkings", "fanduel", "betmgm", "williamhill_us"]
SHARP_BOOKS = ["pinnacle"]
PROP_BOOKS = ["hardrockbet", "draftkings"]
ODDS_RESERVE = 20
# Dec 1 2026 (weekly review): pace guard (dailyodds.run). The key ran dry on Nov 23 with a week of games left. Behind
# pace (credits left minus the reserve below ODDS_PACE_SHARE of an even share of the month for the days left), line
# refreshes wait ODDS_PACE_LINES_HOURS (near-start pulls stay) and the per-game floor is not raised past the day's share.
ODDS_MONTH_CREDITS = 500
ODDS_PACE_SHARE = 0.8
ODDS_PACE_LINES_HOURS = 20
ODDS_LINES_EVERY_HOURS = 6
ODDS_PREKO_HOURS = 1.5
# Closing prices for prop plays (Nov 11 2026). A game with a locked prop play gets one more pull of that play's market
# inside PROP_CLOSE_HOURS of the start: same reach as before (the 6:45pm and 8:40pm ET runs cover every tip).
# These pulls come before everything else. When the day's allowance is used up they are taken anyway and paid back by
# skipping alt-line pulls on later runs: at most ALT_CUT_SHARE of a run's main alt pulls (latest games first), and no
# more than CLOSE_DEBT_MAX credits owed at once (past that, closing pulls wait for the day's allowance).
PROP_CLOSE_PULL = True
PROP_CLOSE_HOURS = 2.0
ALT_CUT_SHARE = 0.5
CLOSE_DEBT_MAX = 6
ODDS_PROP_MARKETS = ["player_points", "player_rebounds", "player_assists", "player_threes", "player_points_rebounds_assists"]
ALT_MARKETS = ["team_totals", "alternate_spreads", "alternate_totals"]
ALT_BOOKS = ["hardrockbet", "pinnacle"]
ALT_HOURS = 6.0


def odds_key():
    return os.environ.get("ODDS_API_KEY_NBA", "").strip()

# props (props.py)
PROP_STATS = ["pts", "reb", "ast", "fg3m", "pra"]
RATE_DECAY = 0.95                # per game: a player's per-minute rates (half-life about 14 games)
MIN_DECAY = 0.80                 # per game: expected minutes lean on the last few games
PRIOR_MIN = 60.0                 # minutes of position-average play mixed into each player's rates
MIN_SD = 0.18                    # game-to-game minutes noise (share of expected minutes)
BLOWOUT_START = 14               # margin where starters start losing minutes
BLOWOUT_PER_PT = 0.012           # share of minutes lost per point beyond that (starters)
TEAM_MIN = 240.0
USAGE_POW = 1.15
PTS_VAR_A = 1.6                  # points spread: variance = A x mean + mean^2 / DISP (fit Oct 30 2026)
LINK = {"pts": 1.0, "ast": 0.7, "fg3m": 0.8, "reb": 0.5}   # how much each stat follows the simulated team score
DISP = {"pts": 5.0, "reb": 8.0, "ast": 6.0, "fg3m": 4.0}   # gamma-Poisson size; fit Oct 30 2026 by tools/nba_props_check.py (2025-26 nights)
INJ_PLAY = {"out": 0.0, "doubtful": 0.15, "questionable": 0.55, "probable": 0.95, "day-to-day": 0.68, "suspen": 0.0}
# day-to-day was 0.75: 192 listed, 60% played (Dec 15 2026 review, moved halfway); suspended players were read as 0.75 (0 of 4 played)
# Chance to play for someone NOT on the report (props.dress_x: 1, share of the last 5 team games, played the last one,
# usual minutes / 10). Fit on the graded nights through Dec 13 2026; check with tools/nba_minutes_check.py
DRESS_COEF = (-3.695, 2.932, 1.026, 1.484)
ALT_FIX_SINCE = "2026-12-15"     # alt tickets learn their correction from tickets built on or after this date
PROP_PLAY_MIN = 0.07
PROP_PLAY_MAX = 0.12
BLOCKED = set()
PROP_CAP_GAME = 2
PROP_CAP_NIGHT = 8
PARLAY_LOCK_HOUR = 17

# alt-line parlays (same targets as NHL)
ALT_LEG_RANGE = (0.70, 0.95)
ALT_LEG_RANGE_TEAM = (0.70, 0.92)
ALT_TARGET_P = (0.444, 0.50)
ALT_SIZES = (4, 3)
ALT_BEAM = 400
ALT_TICKET_K = 30
ALT_BET_CUSHION = 0.07
ALT_LADDER = {"pts": (9.5, 5.0), "reb": (1.5, 2.0), "ast": (1.5, 2.0), "fg3m": (0.5, 1.0)}   # (lowest line, step) on Hard Rock's alt ladders
ALT_RUNGS_BELOW = 2              # alt legs go at most 2 rungs below the book's main line
# Nov 3 2026 review: Hard Rock's lowest alt rung sits only so far under its main line (probe "nbamain", 2 games,
# 96 player lines): points 2-9 under, rebounds and assists 1-4, threes 0-2. The 2-rung rule put 21 of 162 possible legs
# on rungs Hard Rock doesn't list (e.g. 9.5 points under a 19.5 main, 1.5 rebounds under 5.5). Legs now stay within
# this many points/boards/assists/threes of the main line (1 of 127 legs off the ladder in the same probe).
ALT_MAX_DROP = {"pts": 8.0, "reb": 2.0, "ast": 2.0, "fg3m": 1.0}
ALT_MIN_MINUTES = 20.0           # alt legs only for players expected to play 20+ minutes (the ones with posted ladders)
ALT_MAX_TEAM_LEGS = 2
ALT_SPEC = {"spread": (-15.5, 15.5, 1.0), "total": (200.5, 250.5, 1.0), "team_total": (95.5, 130.5, 1.0)}
ALT_LEG_SPEC = {"spread": (-12.5, 20.5, 1.0), "total": (195.5, 255.5, 1.0), "team_total": (95.5, 130.5, 1.0)}
ALT_DAILY_CAP = 4

# prop play guards (same as NHL)
PROP_CAP_PER_GAME = {}
PROP_ONEWAY_SHARE = 0.80
PROP_CAP_ONEWAY = 4
PROP_BIAS_DECAY = 0.90
PROP_SIDE_K_STATS = set()
PROP_SIDE_K_MIN = 50

# edge parlays: 2 prop plays from 2 different games
EDGE_LEGS = 2
EDGE_MAX_PER_DAY = 3
EDGE_PAUSED = False
EDGE_MIN_EV = 5.0
