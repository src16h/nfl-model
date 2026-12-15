"""Soccer sharp prices (Dec 15 2026): an empty exchange book is not a referee; no goals line, no goals ladder."""
from soccermodel import market as MK
from soccermodel import odds as O


def test_empty_exchange_book_is_not_a_price():
    assert not O.real_sharp({"ml_home": -2500, "ml_draw": -1000, "ml_away": -1000})
    assert not O.real_sharp({"ml_home": -2500, "ml_draw": -10000, "ml_away": 118})
    assert O.real_sharp({"ml_home": 360, "ml_draw": 255, "ml_away": -113})
    assert O.real_sharp({"ml_home": 174, "ml_draw": 235, "ml_away": 194})


def _ev(books):
    mk = lambda h, d, a: [{"key": "h2h", "outcomes": [{"name": "A", "price": h}, {"name": "Draw", "price": d}, {"name": "B", "price": a}]}]
    return {"id": "1", "commence_time": "2026-12-19T15:00:00Z", "home_team": "A", "away_team": "B",
            "bookmakers": [{"key": k, "title": k, "markets": mk(*v)} for k, v in books.items()]}


def test_best_book_drops_empty_exchange():
    rec = O._best_book(_ev({"hardrockbet": (220, 220, 120), "betfair_ex_uk": (-1000, -1000, -2500)}))
    assert rec and "sharp" not in rec
    rec = O._best_book(_ev({"hardrockbet": (220, 220, 120), "pinnacle": (230, 225, 130)}))
    assert rec["sharp"]["ml_home"] == 230


def test_no_total_no_grid():
    sh = {"ml_home": 174, "ml_draw": 235, "ml_away": 194}
    assert MK.from_sharp(sh, 0.04) is None
    assert MK.from_sharp({**sh, "total": 2.5, "over_odds": 105, "under_odds": -115}, 0.04) is not None
