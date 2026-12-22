# Weekly model review, 2026-12-22

Flags first (high, then medium, then info). Every number is a graded record from the site's own data.

| Level | Sport | What | Why |
|---|---|---|---|
| high | CFB | losing: picks / total | 49-67, -22.69u, -19.6% (z -2.22) |
| high | CFB | said vs hit: calibration / rec | said 49.1%, hit 55.5% over 1134 (z 4.31) |
| high | CFB | said vs hit: calibration / rec_yds | said 49.6%, hit 55.2% over 794 (z 3.16) |
| high | NHL | losing: picks / ml | 233-297, -67.05u, -12.7% (z -3.07) |
| high | NHL | losing: picks / total | 246-284, -55.18u, -10.4% (z -2.52) |
| high | Soccer | losing: picks_by_league / champ / 1x2 | 35-98, -26.68u, -20.1% (z -2.44) |
| high | Soccer | losing: picks_by_league / champ / total | 58-75, -23.87u, -17.9% (z -2.18) |
| medium | CFB | losing: picks / spread | 50-65, -19.61u, -17.1% (z -1.92) |
| medium | CFB | losing: picks / ml | 53-57, -10.01u, -9.1% (z -1.0) |
| medium | CFB | losing: early_totals | 17-18, -2.88u, -8.2% (z -0.51) |
| medium | CFB | losing: plays | 19-22, -4.98u, -12.1% (z -0.82) |
| medium | CFB | parlays losing even at the bet-at price: alt | 14-23, -3.97u (-10.7%) at the shortest price the page says to take |
| medium | NBA | losing: picks / total | 165-179, -29.32u, -8.5% (z -1.66) |
| medium | NBA | said vs hit: alt (tickets) | said 48.6%, hit 60.0% over 35 (z 1.35) |
| medium | NBA | said vs hit: cross_parlays / by_style / mix (tickets) | said 44.7%, hit 36.1% over 36 (z -1.04) |
| medium | NBA | diagnosed: pts Unders | plays 9-11 (-15.4%); top cause: Projection bias: results ran 1.63 above the model's middle number on 2576 pts props, while the book's line missed by only +0.27. The model's |
| medium | NFL | said vs hit: tds / Anytime TD / bins / 5 | said 69.7%, hit 80.0% over 30 (z 1.23) |
| medium | NFL | diagnosed: pass_yds Overs | plays 3-3 (-5.2%); top cause: Overconfidence: the model gave the bet side 67.4% and it hit 54.8% over 126. Shrink this prop type's chance toward the book's (betrules real |
| medium | NFL | diagnosed: pass_yds Unders | plays 3-2 (13.9%); top cause: Overconfidence: the model gave the bet side 61.5% and it hit 41.8% over 110. Shrink this prop type's chance toward the book's (betrules real |
| medium | NFL | diagnosed: rec Overs | plays 8-17 (-34.7%); top cause: Overconfidence: the model gave the bet side 52.3% and it hit 32.0% over 25. Shrink this prop type's chance toward the book's (betrules reali |
| medium | NFL | diagnosed: rec Unders | plays 10-11 (-13.7%); top cause: Role / volume: lines over 2.5 did much worse (30.0% vs 63.6%). High lines are stars the market prices sharply; the model adds little there. |
| medium | NFL | diagnosed: rec_yds Overs | plays 21-18 (2.0%); top cause: No flaw found, and the plays are at break-even or better. If this type is paused, the gate's shadow record decides when it comes back (40+ g |
| medium | NFL | diagnosed: rush_yds Overs | plays 2-4 (-37.5%); top cause: Overconfidence: the model gave the bet side 70.8% and it hit 43.3% over 353. Shrink this prop type's chance toward the book's (betrules real |
| medium | NHL | said vs hit: alt_hr (tickets) | said 66.0%, hit 56.5% over 23 (z -0.96) |
| medium | NHL | said vs hit: cross_parlays (tickets) | said 47.6%, hit 56.8% over 81 (z 1.66) |
| medium | NHL | said vs hit: cross_parlays / by_style / mix (tickets) | said 47.7%, hit 58.5% over 41 (z 1.38) |
| medium | NHL | diagnosed: points Overs | plays 5-17 (-32.7%); top cause: No single cause stands out: the losses look like the model having no edge on this prop type rather than one fixable flaw. Keep it paused (sh |
| medium | NHL | diagnosed: points Unders | plays 106-104 (-4.8%); top cause: Overconfidence: the model gave the bet side 55.7% and it hit 34.2% over 38. Shrink this prop type's chance toward the book's (betrules reali |
| medium | Soccer | losing: picks / 1x2 | 80-225, -29.1u, -9.5% (z -1.75) |
| medium | Soccer | losing: picks / total | 151-154, -26.93u, -8.8% (z -1.62) |
| medium | Soccer | losing: picks_by_league / epl / 1x2 | 22-67, -7.47u, -8.4% (z -0.83) |
| info | NFL | winning: alt_plays | 13-34, +10.87u, +23.1% (z 1.67) |
| info | NFL | winning: live_record / picks / total | 99-76, +14.0u, +8.0% (z 1.11) |

## Drawdowns and baselines

Every bet record in betting order (worst drop from a high point, longest losing run), and the model next to a dumb baseline on the same games. A record only counts as an edge if it beats the baseline.

| Sport | Record | Bets | Units | Return | Max drawdown | Longest losing run |
|---|---|---|---|---|---|---|
| NFL | game plays | 9 | -4.14 | -46.0% | -4.14u | 3 |
| NFL | prop plays | 161 | -0.03 | -0.0% | -21.51u | 7 |
| NHL | game plays (recent list only) | 60 | +7.02 | 11.7% | -8.0u | 8 |
| NHL | prop plays | 465 | -13.57 | -2.9% | -36.07u | 6 |
| NBA | game plays | 8 | -8.0 | -100.0% | -8.0u | 8 |
| NBA | prop plays | 76 | +0.67 | 0.9% | -10.89u | 6 |
| CFB | game plays | 41 | -4.98 | -12.1% | -7.14u | 6 |
| CFB | prop plays | 240 | +13.54 | 5.6% | -15.93u | 6 |
| Soccer | game plays | 24 | +6.95 | 29.0% | -4.0u | 4 |

| Sport | What | Model | Baseline |
|---|---|---|---|
| NFL | moneyline leans | 157 bets, +10.44u (6.7%) | always the favorite: 157 bets, -2.65u (-1.7%) |
| NFL | prop plays | 161 bets, -0.03u (-0.0%) | every lean of the same types: 3361 bets, -169.25u (-5.0%) |
| NHL | moneyline leans | 515 bets, -67.05u (-13.0%) | always the favorite: 515 bets, +13.64u (2.6%) |
| NHL | moneyline plays | 23 bets, +4.47u (19.4%) | always the favorite: 23 bets, -3.02u (-13.1%) |
| NHL | prop plays | 465 bets, -13.57u (-2.9%) | every lean of the same types: 7916 bets, -256.7u (-3.2%) |
| NBA | moneyline leans | 343 bets, -25.25u (-7.4%) | always the favorite: 343 bets, -20.12u (-5.9%) |
| NBA | moneyline plays | 3 bets, -3.0u (-100.0%) | always the favorite: 3 bets, +0.38u (12.8%) |
| NBA | prop plays | 76 bets, +0.67u (0.9%) | every lean of the same types: 3474 bets, -113.85u (-3.3%) |
| CFB | moneyline leans | 247 bets, -17.59u (-7.1%) | always the favorite: 247 bets, -21.86u (-8.9%) |
| CFB | moneyline plays | 2 bets, -2.0u (-100.0%) | always the favorite: 2 bets, +0.13u (6.7%) |
| CFB | prop plays | 240 bets, +13.54u (5.6%) | every lean of the same types: 2125 bets, -120.98u (-5.7%) |
| Soccer | moneyline leans | 296 bets, -29.1u (-9.8%) | always the favorite: 296 bets, -17.78u (-6.0%) |
| Soccer | moneyline plays | 4 bets, -0.4u (-10.0%) | always the favorite: 4 bets, +1.31u (32.8%) |

### Scheduled runs: how late each slot started (last 7 days)

First run of the workflow after each cron time (the Clock's dispatch, or a backup cron run). "Backups that ran" are late cron runs the guard let through: they re-run a covered slot and spend credits.

| Workflow | Slots | Median delay | Worst | Missed slots | Backups that ran |
|---|---|---|---|---|---|
| cfb.yml | 14 | 0 min | 0 min | 0 | 0 |
| nba.yml | 28 | 0 min | 0 min | 0 | 0 |
| nhl.yml | 28 | 0 min | 0 min | 0 | 0 |
| review.yml | 1 | 0 min | 0 min | 0 | 0 |
| soccer.yml | 20 | 0 min | 0 min | 0 | 0 |
| weekly.yml | 15 | 0 min | 0 min | 0 | 1 (12-15 16:37) |


## Prop diagnoses
Every prop type that is losing (20+ plays, -8% or worse) or paused, with what's driving it.

### NFL pass_yds Overs
Plays 3-3 (-0.31u, -5.2%); every Over lean 69-57 (3.1%). Checks use every lean on this side (too few plays).

**Likely causes, most likely first:**
1. Overconfidence: the model gave the bet side 67.4% and it hit 54.8% over 126. Shrink this prop type's chance toward the book's (betrules realization k) or raise its edge bar.

<details><summary>All checks</summary>

```
{
 "projection": {
  "n": 236,
  "actual_minus_model": -2.83,
  "actual_minus_line": 4.36,
  "over_rate_at_fair": 50.4,
  "over_rate_z": 0.13
 },
 "calibration_p_raw": {
  "n": 126,
  "said": 67.4,
  "hit": 54.8
 },
 "book_said": {
  "n": 126,
  "book": 50.0,
  "hit": 54.8
 },
 "by_edge": [
  {
   "edge": "4-8",
   "n": 27,
   "w": 15,
   "l": 12,
   "pct": 55.6,
   "units": 1.2,
   "roi": 4.4
  },
  {
   "edge": "8-+",
   "n": 99,
   "w": 54,
   "l": 45,
   "pct": 54.5,
   "units": 2.67,
   "roi": 2.7
  }
 ],
 "plays_vs_leans": {
  "plays": {
   "n": 6,
   "w": 3,
   "l": 3,
   "pct": 50.0,
   "units": -0.31,
   "roi": -5.2
  },
  "all_leans": {
   "n": 126,
   "w": 69,
   "l": 57,
   "pct": 54.8,
   "units": 3.86,
   "roi": 3.1
  }
 },
 "price": {
  "avg_breakeven": 53.1,
  "hit": 54.8,
  "heavy_juice_share": 0.0
 },
 "line_size": {
  "<= 205.5": {
   "n": 66,
   "w": 37,
   "l": 29,
   "pct": 56.1,
   "units": 3.55,
   "roi": 5.4
  },
  "> 205.5": {
   "n": 60,
   "w": 32,
   "l": 28,
   "pct": 53.3,
   "units": 0.32,
   "roi": 0.5
  }
 },
 "zeros": {
  "n": 2,
  "of": 126,
  "share": 1.6
 },
 "clustering": [
  {
   "date": "w04",
   "n": 15,
   "w": 8,
   "l": 7,
   "pct": 53.3,
   "units": 0.15,
   "roi": 1.0
  },
  {
   "date": "w09",
   "n": 13,
   "w": 2,
   "l": 11,
   "pct": 15.4,
   "units": -9.2,
   "roi": -70.8
  },
  {
   "date": "w14",
   "n": 13,
   "w": 10,
   "l": 3,
   "pct": 76.9,
   "units": 5.7,
   "roi": 43.8
  }
 ],
 "trend": {
  "early": {
   "n": 57,
   "w": 32,
   "l": 25,
   "pct": 56.1,
   "units": 3.6,
   "roi": 6.3
  },
  "recent": {
   "n": 69,
   "w": 37,
   "l": 32,
   "pct": 53.6,
   "units": 0.26,
   "roi": 0.4
  }
 }
}
```
</details>

### NFL pass_yds Unders
Plays 3-2 (+0.69u, 13.9%); every Under lean 46-64 (-21.3%). Checks use every lean on this side (too few plays).

**Likely causes, most likely first:**
1. Overconfidence: the model gave the bet side 61.5% and it hit 41.8% over 110. Shrink this prop type's chance toward the book's (betrules realization k) or raise its edge bar.
2. Bigger edges did worse (34.7% at 8+ points vs 57% below): big gaps from the book usually mean news the model can't see (injury, role, lineup). Cap the edge for pass_yds lower.

<details><summary>All checks</summary>

```
{
 "projection": {
  "n": 236,
  "actual_minus_model": -2.83,
  "actual_minus_line": 4.36,
  "over_rate_at_fair": 50.4,
  "over_rate_z": 0.13
 },
 "calibration_p_raw": {
  "n": 110,
  "said": 61.5,
  "hit": 41.8
 },
 "book_said": {
  "n": 110,
  "book": 50.0,
  "hit": 41.8
 },
 "by_edge": [
  {
   "edge": "4-8",
   "n": 35,
   "w": 20,
   "l": 15,
   "pct": 57.1,
   "units": 2.64,
   "roi": 7.5
  },
  {
   "edge": "8-+",
   "n": 75,
   "w": 26,
   "l": 49,
   "pct": 34.7,
   "units": -26.07,
   "roi": -34.8
  }
 ],
 "plays_vs_leans": {
  "plays": {
   "n": 5,
   "w": 3,
   "l": 2,
   "pct": 60.0,
   "units": 0.69,
   "roi": 13.9
  },
  "all_leans": {
   "n": 110,
   "w": 46,
   "l": 64,
   "pct": 41.8,
   "units": -23.43,
   "roi": -21.3
  }
 },
 "price": {
  "avg_breakeven": 53.1,
  "hit": 41.8,
  "heavy_juice_share": 0.0
 },
 "line_size": {
  "<= 244.5": {
   "n": 56,
   "w": 25,
   "l": 31,
   "pct": 44.6,
   "units": -8.93,
   "roi": -16.0
  },
  "> 244.5": {
   "n": 54,
   "w": 21,
   "l": 33,
   "pct": 38.9,
   "units": -14.5,
   "roi": -26.8
  }
 },
 "clustering": [
  {
   "date": "w15",
   "n": 13,
   "w": 6,
   "l": 7,
   "pct": 46.2,
   "units": -1.78,
   "roi": -13.7
  },
  {
   "date": "w08",
   "n": 12,
   "w": 7,
   "l": 5,
   "pct": 58.3,
   "units": 1.24,
   "roi": 10.4
  },
  {
   "date": "w09",
   "n": 12,
   "w": 4,
   "l": 8,
   "pct": 33.3,
   "units": -4.44,
   "roi": -37.0
  }
 ],
 "trend": {
  "early": {
   "n": 45,
   "w": 20,
   "l": 25,
   "pct": 44.4,
   "units": -7.13,
   "roi": -15.8
  },
  "recent": {
   "n": 65,
   "w": 26,
   "l": 39,
   "pct": 40.0,
   "units": -16.31,
   "roi": -25.1
  }
 }
}
```
</details>

### NFL rec Overs
Plays 8-17 (-8.68u, -34.7%); every Over lean 266-288 (-4.8%). Checks use plays.

**Likely causes, most likely first:**
1. Overconfidence: the model gave the bet side 52.3% and it hit 32.0% over 25. Shrink this prop type's chance toward the book's (betrules realization k) or raise its edge bar.

<details><summary>All checks</summary>

```
{
 "projection": {
  "n": 1226,
  "actual_minus_model": 0.37,
  "actual_minus_line": 0.08,
  "over_rate_at_fair": 56.4,
  "over_rate_z": 4.0
 },
 "calibration_p_raw": {
  "n": 25,
  "said": 52.3,
  "hit": 32.0
 },
 "book_said": {
  "n": 25,
  "book": 46.6,
  "hit": 32.0
 },
 "by_edge": [
  {
   "edge": "4-8",
   "n": 25,
   "w": 8,
   "l": 17,
   "pct": 32.0,
   "units": -8.68,
   "roi": -34.7
  }
 ],
 "plays_vs_leans": {
  "plays": {
   "n": 25,
   "w": 8,
   "l": 17,
   "pct": 32.0,
   "units": -8.68,
   "roi": -34.7
  },
  "all_leans": {
   "n": 554,
   "w": 266,
   "l": 288,
   "pct": 48.0,
   "units": -26.5,
   "roi": -4.8
  }
 },
 "price": {
  "avg_breakeven": 49.4,
  "hit": 32.0,
  "heavy_juice_share": 16.0
 },
 "line_size": {
  "<= 3.5": {
   "n": 16,
   "w": 6,
   "l": 10,
   "pct": 37.5,
   "units": -3.22,
   "roi": -20.1
  },
  "> 3.5": {
   "n": 9,
   "w": 2,
   "l": 7,
   "pct": 22.2,
   "units": -5.45,
   "roi": -60.6
  }
 },
 "zeros": {
  "n": 2,
  "of": 25,
  "share": 8.0
 },
 "clustering": [
  {
   "date": "w05",
   "n": 13,
   "w": 4,
   "l": 9,
   "pct": 30.8,
   "units": -5.72,
   "roi": -44.0
  },
  {
   "date": "w04",
   "n": 12,
   "w": 4,
   "l": 8,
   "pct": 33.3,
   "units": -2.95,
   "roi": -24.6
  }
 ]
}
```
</details>

### NFL rec Unders
Plays 10-11 (-2.87u, -13.7%); every Under lean 353-319 (-1.7%). Checks use plays.

**Likely causes, most likely first:**
1. Role / volume: lines over 2.5 did much worse (30.0% vs 63.6%). High lines are stars the market prices sharply; the model adds little there.
2. Projection bias: results ran 0.37 above the model's middle number on 1226 rec props, while the book's line missed by only +0.08. The model's level for rec is off; shift it up (or let the prop bias correction learn faster).

<details><summary>All checks</summary>

```
{
 "projection": {
  "n": 1226,
  "actual_minus_model": 0.37,
  "actual_minus_line": 0.08,
  "over_rate_at_fair": 56.4,
  "over_rate_z": 4.0
 },
 "calibration_p_raw": {
  "n": 21,
  "said": 56.7,
  "hit": 47.6
 },
 "book_said": {
  "n": 21,
  "book": 51.4,
  "hit": 47.6
 },
 "by_edge": [
  {
   "edge": "0-4",
   "n": 1,
   "w": 1,
   "l": 0,
   "pct": 100.0,
   "units": 0.71,
   "roi": 71.4
  },
  {
   "edge": "4-8",
   "n": 20,
   "w": 9,
   "l": 11,
   "pct": 45.0,
   "units": -3.59,
   "roi": -17.9
  }
 ],
 "plays_vs_leans": {
  "plays": {
   "n": 21,
   "w": 10,
   "l": 11,
   "pct": 47.6,
   "units": -2.87,
   "roi": -13.7
  },
  "all_leans": {
   "n": 672,
   "w": 353,
   "l": 319,
   "pct": 52.5,
   "units": -11.56,
   "roi": -1.7
  }
 },
 "price": {
  "avg_breakeven": 54.5,
  "hit": 47.6,
  "heavy_juice_share": 14.0
 },
 "line_size": {
  "<= 2.5": {
   "n": 11,
   "w": 7,
   "l": 4,
   "pct": 63.6,
   "units": 1.35,
   "roi": 12.3
  },
  "> 2.5": {
   "n": 10,
   "w": 3,
   "l": 7,
   "pct": 30.0,
   "units": -4.22,
   "roi": -42.2
  }
 },
 "clustering": [
  {
   "date": "w04",
   "n": 12,
   "w": 7,
   "l": 5,
   "pct": 58.3,
   "units": 0.97,
   "roi": 8.1
  },
  {
   "date": "w05",
   "n": 9,
   "w": 3,
   "l": 6,
   "pct": 33.3,
   "units": -3.85,
   "roi": -42.7
  }
 ]
}
```
</details>

### NFL rec_yds Overs
Plays 21-18 (+0.78u, 2.0%); every Over lean 287-283 (-5.2%). Checks use plays.

**Likely causes, most likely first:**
1. No flaw found, and the plays are at break-even or better. If this type is paused, the gate's shadow record decides when it comes back (40+ graded over 3+ weeks, positive return, closing value not negative).

<details><summary>All checks</summary>

```
{
 "projection": {
  "n": 1242,
  "actual_minus_model": 7.11,
  "actual_minus_line": 4.82,
  "over_rate_at_fair": 52.8,
  "over_rate_z": 1.99
 },
 "calibration_p_raw": {
  "n": 39,
  "said": 57.8,
  "hit": 53.8
 },
 "book_said": {
  "n": 39,
  "book": 49.9,
  "hit": 53.8
 },
 "by_edge": [
  {
   "edge": "4-8",
   "n": 24,
   "w": 12,
   "l": 12,
   "pct": 50.0,
   "units": -1.23,
   "roi": -5.1
  },
  {
   "edge": "8-+",
   "n": 15,
   "w": 9,
   "l": 6,
   "pct": 60.0,
   "units": 2.01,
   "roi": 13.4
  }
 ],
 "plays_vs_leans": {
  "plays": {
   "n": 39,
   "w": 21,
   "l": 18,
   "pct": 53.8,
   "units": 0.78,
   "roi": 2.0
  },
  "all_leans": {
   "n": 570,
   "w": 287,
   "l": 283,
   "pct": 50.4,
   "units": -29.75,
   "roi": -5.2
  }
 },
 "price": {
  "avg_breakeven": 52.7,
  "hit": 53.8,
  "heavy_juice_share": 0.0
 },
 "line_size": {
  "<= 32.5": {
   "n": 21,
   "w": 11,
   "l": 10,
   "pct": 52.4,
   "units": -0.13,
   "roi": -0.6
  },
  "> 32.5": {
   "n": 18,
   "w": 10,
   "l": 8,
   "pct": 55.6,
   "units": 0.91,
   "roi": 5.0
  }
 },
 "zeros": {
  "n": 1,
  "of": 39,
  "share": 2.6
 },
 "clustering": [
  {
   "date": "w06",
   "n": 14,
   "w": 9,
   "l": 5,
   "pct": 64.3,
   "units": 3.01,
   "roi": 21.5
  },
  {
   "date": "w05",
   "n": 13,
   "w": 3,
   "l": 10,
   "pct": 23.1,
   "units": -7.34,
   "roi": -56.5
  },
  {
   "date": "w04",
   "n": 12,
   "w": 9,
   "l": 3,
   "pct": 75.0,
   "units": 5.12,
   "roi": 42.6
  }
 ]
}
```
</details>

### NFL rush_yds Overs
Plays 2-4 (-2.25u, -37.5%); every Over lean 153-200 (-18.2%). Checks use every lean on this side (too few plays).

**Likely causes, most likely first:**
1. Overconfidence: the model gave the bet side 70.8% and it hit 43.3% over 353. Shrink this prop type's chance toward the book's (betrules realization k) or raise its edge bar.

<details><summary>All checks</summary>

```
{
 "projection": {
  "n": 657,
  "actual_minus_model": 1.89,
  "actual_minus_line": 3.54,
  "over_rate_at_fair": 43.1,
  "over_rate_z": -3.51
 },
 "calibration_p_raw": {
  "n": 353,
  "said": 70.8,
  "hit": 43.3
 },
 "book_said": {
  "n": 353,
  "book": 49.8,
  "hit": 43.3
 },
 "by_edge": [
  {
   "edge": "4-8",
   "n": 58,
   "w": 19,
   "l": 39,
   "pct": 32.8,
   "units": -22.13,
   "roi": -38.1
  },
  {
   "edge": "8-+",
   "n": 295,
   "w": 134,
   "l": 161,
   "pct": 45.4,
   "units": -41.95,
   "roi": -14.2
  }
 ],
 "plays_vs_leans": {
  "plays": {
   "n": 6,
   "w": 2,
   "l": 4,
   "pct": 33.3,
   "units": -2.25,
   "roi": -37.5
  },
  "all_leans": {
   "n": 353,
   "w": 153,
   "l": 200,
   "pct": 43.3,
   "units": -64.08,
   "roi": -18.2
  }
 },
 "price": {
  "avg_breakeven": 52.9,
  "hit": 43.3,
  "heavy_juice_share": 0.0
 },
 "line_size": {
  "<= 16.5": {
   "n": 179,
   "w": 76,
   "l": 103,
   "pct": 42.5,
   "units": -35.41,
   "roi": -19.8
  },
  "> 16.5": {
   "n": 174,
   "w": 77,
   "l": 97,
   "pct": 44.3,
   "units": -28.67,
   "roi": -16.5
  }
 },
 "zeros": {
  "n": 30,
  "of": 324,
  "share": 9.3
 },
 "clustering": [
  {
   "date": "w04",
   "n": 40,
   "w": 19,
   "l": 21,
   "pct": 47.5,
   "units": -3.84,
   "roi": -9.6
  },
  {
   "date": "w08",
   "n": 38,
   "w": 13,
   "l": 25,
   "pct": 34.2,
   "units": -13.3,
   "roi": -35.0
  },
  {
   "date": "w05",
   "n": 35,
   "w": 19,
   "l": 16,
   "pct": 54.3,
   "units": 0.84,
   "roi": 2.4
  }
 ],
 "trend": {
  "early": {
   "n": 176,
   "w": 77,
   "l": 99,
   "pct": 43.8,
   "units": -30.2,
   "roi": -17.2
  },
  "recent": {
   "n": 177,
   "w": 76,
   "l": 101,
   "pct": 42.9,
   "units": -33.88,
   "roi": -19.1
  }
 }
}
```
</details>

### NHL points Overs
Plays 5-17 (-7.2u, -32.7%); every Over lean 80-173 (-18.6%). Checks use plays.

**Likely causes, most likely first:**
1. No single cause stands out: the losses look like the model having no edge on this prop type rather than one fixable flaw. Keep it paused (shadow plays keep grading it) until the gate's evidence says otherwise.

<details><summary>All checks</summary>

```
{
 "projection": {
  "n": 1289,
  "actual_minus_model": 0.06,
  "actual_minus_line": 0.03,
  "over_rate_at_fair": 41.0,
  "over_rate_z": -6.43
 },
 "by_edge": [],
 "plays_vs_leans": {
  "plays": {
   "n": 22,
   "w": 5,
   "l": 17,
   "pct": 22.7,
   "units": -7.2,
   "roi": -32.7
  },
  "all_leans": {
   "n": 253,
   "w": 80,
   "l": 173,
   "pct": 31.6,
   "units": -47.05,
   "roi": -18.6
  }
 },
 "price": {
  "avg_breakeven": 31.4,
  "hit": 22.7,
  "heavy_juice_share": 0.0
 },
 "line_size": {
  "<= 0.5": {
   "n": 22,
   "w": 5,
   "l": 17,
   "pct": 22.7,
   "units": -7.2,
   "roi": -32.7
  },
  "> 0.5": {
   "n": 0,
   "w": 0,
   "l": 0,
   "pct": null,
   "units": 0,
   "roi": null
  }
 },
 "zeros": {
  "n": 0,
  "of": 0,
  "share": 0.0
 },
 "clustering": [
  {
   "date": "2026-10-08",
   "n": 7,
   "w": 1,
   "l": 6,
   "pct": 14.3,
   "units": -3.25,
   "roi": -46.4
  },
  {
   "date": "2026-10-09",
   "n": 7,
   "w": 0,
   "l": 7,
   "pct": 0.0,
   "units": -7.0,
   "roi": -100.0
  },
  {
   "date": "2026-10-10",
   "n": 4,
   "w": 0,
   "l": 4,
   "pct": 0.0,
   "units": -4.0,
   "roi": -100.0
  }
 ],
 "trend": {
  "early": {
   "n": 14,
   "w": 1,
   "l": 13,
   "pct": 7.1,
   "units": -10.25,
   "roi": -73.2
  },
  "recent": {
   "n": 8,
   "w": 4,
   "l": 4,
   "pct": 50.0,
   "units": 3.05,
   "roi": 38.1
  }
 }
}
```
</details>

### NHL points Unders
Plays 106-104 (-10.14u, -4.8%); every Under lean 602-434 (-1.3%). Checks use plays.

**Likely causes, most likely first:**
1. Overconfidence: the model gave the bet side 55.7% and it hit 34.2% over 38. Shrink this prop type's chance toward the book's (betrules realization k) or raise its edge bar.
2. Role / volume: lines at or under 0.5 did much worse (49.2% vs 69.2%). Low lines are bench and low-volume players whose minutes swing; restrict to starters.

<details><summary>All checks</summary>

```
{
 "projection": {
  "n": 1289,
  "actual_minus_model": 0.06,
  "actual_minus_line": 0.03,
  "over_rate_at_fair": 41.0,
  "over_rate_z": -6.43
 },
 "calibration_p_raw": {
  "n": 202,
  "said": 52.7,
  "hit": 49.0
 },
 "calibration_p_adj": {
  "n": 38,
  "said": 55.7,
  "hit": 34.2
 },
 "book_said": {
  "n": 202,
  "book": 49.0,
  "hit": 49.0
 },
 "by_edge": [
  {
   "edge": "0-4",
   "n": 104,
   "w": 41,
   "l": 63,
   "pct": 39.4,
   "units": -24.65,
   "roi": -23.7
  },
  {
   "edge": "4-8",
   "n": 65,
   "w": 38,
   "l": 27,
   "pct": 58.5,
   "units": 5.02,
   "roi": 7.7
  },
  {
   "edge": "8-+",
   "n": 17,
   "w": 11,
   "l": 6,
   "pct": 64.7,
   "units": 3.05,
   "roi": 17.9
  }
 ],
 "plays_vs_leans": {
  "plays": {
   "n": 210,
   "w": 106,
   "l": 104,
   "pct": 50.5,
   "units": -10.14,
   "roi": -4.8
  },
  "all_leans": {
   "n": 1036,
   "w": 602,
   "l": 434,
   "pct": 58.1,
   "units": -13.71,
   "roi": -1.3
  }
 },
 "price": {
  "avg_breakeven": 52.8,
  "hit": 50.5,
  "heavy_juice_share": 27.0,
  "heavy_juice": {
   "n": 57,
   "w": 37,
   "l": 20,
   "pct": 64.9,
   "units": -1.15,
   "roi": -2.0
  }
 },
 "line_size": {
  "<= 0.5": {
   "n": 197,
   "w": 97,
   "l": 100,
   "pct": 49.2,
   "units": -11.02,
   "roi": -5.6
  },
  "> 0.5": {
   "n": 13,
   "w": 9,
   "l": 4,
   "pct": 69.2,
   "units": 0.88,
   "roi": 6.8
  }
 },
 "clustering": [
  {
   "date": "2026-10-15",
   "n": 53,
   "w": 26,
   "l": 27,
   "pct": 49.1,
   "units": -5.83,
   "roi": -11.0
  },
  {
   "date": "2026-10-17",
   "n": 39,
   "w": 21,
   "l": 18,
   "pct": 53.8,
   "units": 2.39,
   "roi": 6.1
  },
  {
   "date": "2026-10-19",
   "n": 38,
   "w": 13,
   "l": 25,
   "pct": 34.2,
   "units": -13.08,
   "roi": -34.4
  }
 ],
 "trend": {
  "early": {
   "n": 24,
   "w": 17,
   "l": 7,
   "pct": 70.8,
   "units": 5.98,
   "roi": 24.9
  },
  "recent": {
   "n": 186,
   "w": 89,
   "l": 97,
   "pct": 47.8,
   "units": -16.12,
   "roi": -8.7
  }
 }
}
```
</details>

### NBA pts Unders
Plays 9-11 (-3.08u, -15.4%); every Under lean 969-869 (-1.4%). Checks use plays.

**Likely causes, most likely first:**
1. Projection bias: results ran 1.63 above the model's middle number on 2576 pts props, while the book's line missed by only +0.27. The model's level for pts is off; shift it up (or let the prop bias correction learn faster).

<details><summary>All checks</summary>

```
{
 "projection": {
  "n": 2576,
  "actual_minus_model": 1.63,
  "actual_minus_line": 0.27,
  "over_rate_at_fair": 55.4,
  "over_rate_z": 5.52
 },
 "calibration_p_raw": {
  "n": 20,
  "said": 58.3,
  "hit": 45.0
 },
 "calibration_p_adj": {
  "n": 20,
  "said": 55.5,
  "hit": 45.0
 },
 "book_said": {
  "n": 20,
  "book": 49.0,
  "hit": 45.0
 },
 "by_edge": [
  {
   "edge": "4-8",
   "n": 4,
   "w": 1,
   "l": 3,
   "pct": 25.0,
   "units": -2.0,
   "roi": -50.0
  },
  {
   "edge": "8-+",
   "n": 16,
   "w": 8,
   "l": 8,
   "pct": 50.0,
   "units": -1.08,
   "roi": -6.7
  }
 ],
 "plays_vs_leans": {
  "plays": {
   "n": 20,
   "w": 9,
   "l": 11,
   "pct": 45.0,
   "units": -3.08,
   "roi": -15.4
  },
  "all_leans": {
   "n": 1838,
   "w": 969,
   "l": 869,
   "pct": 52.7,
   "units": -25.56,
   "roi": -1.4
  }
 },
 "price": {
  "avg_breakeven": 52.4,
  "hit": 45.0,
  "heavy_juice_share": 0.0
 },
 "line_move": {
  "n": 20,
  "avg_pts_toward_play": 0.0,
  "toward": 0,
  "against": 0
 },
 "line_size": {
  "<= 14.5": {
   "n": 12,
   "w": 5,
   "l": 7,
   "pct": 41.7,
   "units": -2.58,
   "roi": -21.5
  },
  "> 14.5": {
   "n": 8,
   "w": 4,
   "l": 4,
   "pct": 50.0,
   "units": -0.5,
   "roi": -6.2
  }
 },
 "clustering": [
  {
   "date": "2026-10-31",
   "n": 8,
   "w": 4,
   "l": 4,
   "pct": 50.0,
   "units": -0.56,
   "roi": -7.0
  },
  {
   "date": "2026-11-04",
   "n": 6,
   "w": 2,
   "l": 4,
   "pct": 33.3,
   "units": -2.09,
   "roi": -34.8
  },
  {
   "date": "2026-11-01",
   "n": 4,
   "w": 2,
   "l": 2,
   "pct": 50.0,
   "units": -0.43,
   "roi": -10.8
  }
 ],
 "trend": {
  "early": {
   "n": 12,
   "w": 6,
   "l": 6,
   "pct": 50.0,
   "units": -0.99,
   "roi": -8.2
  },
  "recent": {
   "n": 8,
   "w": 3,
   "l": 5,
   "pct": 37.5,
   "units": -2.09,
   "roi": -26.1
  }
 }
}
```
</details>


## NFL
Updated 12.8 hours ago, odds from odds_api, credits left 86.

| Record | W-L | Hit | Units | Return | z |
|---|---|---|---|---|---|
| live_record / picks / total | 99-76 | 56.6% | 14.0 | 8.0% | 1.11 |
| live_record / picks / moneyline | 108-65 | 62.4% | 10.44 | 6.0% | 0.84 |
| live_record / picks / spread | 90-77 | 53.9% | 4.82 | 2.9% | 0.39 |
| plays_record / props | 85-76 | 52.8% | -0.03 | -0.0% | -0.0 |
| alt_plays | 13-34 | 27.7% | 10.87 | 23.1% | 1.67 |
| alt_plays / by_market / spread | 8-31 | 20.5% | 5.28 | 13.6% | 0.89 |
| live_record / picks_by_week / 4 / total | 6-10 | 37.5% | -4.55 | -28.4% | -1.2 |
| live_record / picks_by_week / 4 / moneyline | 9-7 | 56.2% | None | None% | None |
| live_record / picks_by_week / 12 / total | 10-6 | 62.5% | 3.09 | 19.3% | 0.81 |
| live_record / picks_by_week / 12 / moneyline | 9-7 | 56.2% | -1.91 | -11.9% | -0.5 |
| live_record / picks_by_week / 5 / total | 8-7 | 53.3% | 0.27 | 1.8% | 0.07 |
| live_record / picks_by_week / 9 / total | 5-10 | 33.3% | -5.45 | -36.3% | -1.48 |
| live_record / picks_by_week / 9 / moneyline | 12-3 | 80.0% | 2.22 | 14.8% | 0.6 |
| live_record / picks_by_week / 12 / spread | 6-9 | 40.0% | -3.55 | -23.7% | -0.96 |
| live_record / picks_by_week / 14 / total | 10-5 | 66.7% | 4.09 | 27.3% | 1.11 |
| live_record / picks_by_week / 14 / moneyline | 7-8 | 46.7% | -2.75 | -18.3% | -0.75 |
| live_record / picks_by_week / 15 / spread | 9-6 | 60.0% | 2.18 | 14.5% | 0.59 |
| live_record / picks_by_week / 15 / total | 8-7 | 53.3% | 0.27 | 1.8% | 0.07 |
| live_record / picks_by_week / 4 / spread | 5-9 | 35.7% | -4.45 | -31.8% | -1.25 |
| live_record / picks_by_week / 5 / spread | 8-6 | 57.1% | 1.27 | 9.1% | 0.36 |
| live_record / picks_by_week / 5 / moneyline | 10-4 | 71.4% | 5.51 | 39.4% | 1.55 |
| live_record / picks_by_week / 6 / spread | 5-9 | 35.7% | -4.45 | -31.8% | -1.25 |
| live_record / picks_by_week / 6 / total | 9-5 | 64.3% | 3.18 | 22.7% | 0.89 |
| live_record / picks_by_week / 6 / moneyline | 6-8 | 42.9% | -3.6 | -25.7% | -1.01 |
| live_record / picks_by_week / 7 / total | 7-7 | 50.0% | -0.64 | -4.6% | -0.18 |
| live_record / picks_by_week / 7 / moneyline | 10-4 | 71.4% | 3.28 | 23.4% | 0.92 |
| live_record / picks_by_week / 8 / spread | 9-5 | 64.3% | 3.18 | 22.7% | 0.89 |
| live_record / picks_by_week / 8 / total | 9-5 | 64.3% | 3.18 | 22.7% | 0.89 |
| live_record / picks_by_week / 8 / moneyline | 11-3 | 78.6% | 3.39 | 24.2% | 0.95 |
| live_record / picks_by_week / 9 / spread | 9-5 | 64.3% | 3.18 | 22.7% | 0.89 |
| live_record / picks_by_week / 10 / spread | 8-6 | 57.1% | 1.27 | 9.1% | 0.36 |
| live_record / picks_by_week / 10 / total | 8-6 | 57.1% | 1.27 | 9.1% | 0.36 |
| live_record / picks_by_week / 10 / moneyline | 7-7 | 50.0% | -0.82 | -5.9% | -0.23 |
| live_record / picks_by_week / 13 / spread | 9-5 | 64.3% | 3.18 | 22.7% | 0.89 |
| live_record / picks_by_week / 13 / total | 11-3 | 78.6% | 7.0 | 50.0% | 1.97 |
| live_record / picks_by_week / 13 / moneyline | 9-5 | 64.3% | -0.77 | -5.5% | -0.22 |
| live_record / picks_by_week / 14 / spread | 6-8 | 42.9% | -2.55 | -18.2% | -0.72 |
| live_record / picks_by_week / 15 / moneyline | 8-6 | 57.1% | 3.7 | 26.4% | 1.04 |
| live_record / picks_by_week / 11 / spread | 8-5 | 61.5% | 2.27 | 17.5% | 0.66 |
| live_record / picks_by_week / 11 / total | 8-5 | 61.5% | 2.27 | 17.5% | 0.66 |

| Said vs hit | n | Said | Hit | Gap | z |
|---|---|---|---|---|---|
| tds / Anytime TD | 2625 | 23.6% | 24.9% | +1.3 | 1.57 |
| tds / Anytime TD / bins / 0 | 359 | 6.2% | 10.3% | +4.1 | 3.22 |
| tds / Anytime TD / bins / 1 | 871 | 15.1% | 15.8% | +0.7 | 0.58 |
| tds / Anytime TD / bins / 2 | 910 | 26.4% | 27.8% | +1.4 | 0.96 |
| tds / Anytime TD / bins / 3 | 345 | 41.2% | 39.7% | -1.5 | -0.57 |
| tds / Anytime TD / bins / 4 | 110 | 56.2% | 58.2% | +2.0 | 0.42 |
| tds / Anytime TD / bins / 5 | 30 | 69.7% | 80.0% | +10.3 | 1.23 |
| tds / 2+ TDs | 2387 | 4.6% | 4.0% | -0.6 | -1.4 |
| tds / 2+ TDs / bins / 0 | 2089 | 2.8% | 2.3% | -0.5 | -1.39 |
| tds / 2+ TDs / bins / 1 | 221 | 13.6% | 11.8% | -1.8 | -0.78 |
| tds / 2+ TDs / bins / 2 | 68 | 26.0% | 26.5% | +0.5 | 0.09 |
| tds / 2+ TDs / bins / 3 | 9 | 40.1% | 22.2% | -17.9 | -1.1 |
| combos / QB + WR1 overs | 302 | 31.5% | 33.8% | +2.3 | 0.86 |
| combos / QB over + opponent team total over | 307 | 25.3% | 27.4% | +2.1 | 0.85 |
| combos / QB over + team covers | 295 | 27.7% | 28.8% | +1.1 | 0.42 |
| combos / QB over + team total over | 307 | 29.6% | 31.9% | +2.3 | 0.88 |
| combos / RB1 anytime TD + team wins | 308 | 28.8% | 30.5% | +1.7 | 0.66 |
| combos / RB1 rush over + team wins | 308 | 26.9% | 24.4% | -2.5 | -0.99 |
| combos / WR1 over + team total over | 313 | 26.2% | 25.2% | -1.0 | -0.4 |
| combos / team total over + game over | 318 | 37.4% | 40.3% | +2.9 | 1.07 |
| combo_total | 2458 | 29.2% | 30.3% | +1.1 | 1.2 |
| alt_parlays (tickets) | 112 | 49.4% | 44.6% | -4.8 | -1.02 |
| alt_parlays (legs) | 399 | 81.7% | 78.4% | -3.3 | -1.7 |
| alt_parlays / by_v / 1 (tickets) | 39 | 46.3% | 38.5% | -7.8 | -0.98 |
| alt_parlays / by_v / 2 (tickets) | 73 | 51.0% | 47.9% | -3.1 | -0.53 |
| alt_mix (tickets) | 60 | 51.3% | 50.0% | -1.3 | -0.2 |
| alt_mix / by_v / 1 (tickets) | 9 | 47.1% | 44.4% | -2.7 | -0.16 |
| alt_mix / by_v / 2 (tickets) | 51 | 52.0% | 51.0% | -1.0 | -0.14 |
| alt_ladder (tickets) | 9 | 58.6% | 77.8% | +19.2 | 1.17 |
| alt_leg_types / QB pass attempts Over | 10 | 77.9% | 60.0% | -17.9 | -1.36 |
| alt_leg_types / QB completions Over | 18 | 79.7% | 44.4% | -35.3 | -3.72 |
| alt_leg_types / QB passing yards Over | 131 | 73.9% | 71.8% | -2.1 | -0.55 |
| alt_leg_types / RB rushing yards Over | 142 | 76.8% | 78.2% | +1.4 | 0.4 |
| alt_leg_types / TE receiving yards Over | 60 | 75.9% | 78.3% | +2.4 | 0.43 |
| alt_leg_types / QB pass attempts Under | 18 | 77.2% | 61.1% | -16.1 | -1.63 |
| alt_leg_types / QB completions Under | 18 | 80.2% | 72.2% | -8.0 | -0.85 |
| alt_leg_types / Receptions Under (any position) | 463 | 83.6% | 79.5% | -4.1 | -2.38 |
| alt_leg_types / WR receiving yards Over | 251 | 75.2% | 77.7% | +2.5 | 0.92 |
| alt_leg_types / Receptions Over (any position) | 154 | 76.4% | 82.5% | +6.1 | 1.78 |
| teasers (legs) | 696 | 68.5% | 69.3% | +0.8 | 0.45 |
| weather / overs (tickets) | 187 | 48.3% | 42.2% | -6.1 | -1.67 |
| cross_parlays (tickets) | 12 | 44.9% | 50.0% | +5.1 | 0.36 |
| cross_parlays (legs) | 36 | 76.6% | 80.6% | +4.0 | 0.57 |
| cross_parlays / by_style / spreads (tickets) | 6 | 44.8% | 50.0% | +5.2 | 0.26 |
| cross_parlays / by_style / mix (tickets) | 6 | 44.9% | 50.0% | +5.1 | 0.25 |

Parlay tickets in units (1 unit a ticket). Bet-at = the shortest price the page says to take, so it is the best case for following the page. Hard Rock's own same-game price isn't in the odds feed.

| Tickets | W-L | At bet-at price | At fair price | At Hard Rock's price |
|---|---|---|---|---|
| alt_parlays | 50-62 | +1.71u (+2.3%) over 73 | -9.47u (-8.5%) over 112 | n/a |
| alt_mix | 30-30 | +3.71u (+7.3%) over 51 | -0.39u (-0.7%) over 60 | n/a |
| alt_ladder | 7-2 | +3.58u (+39.8%) over 9 | +2.75u (+30.6%) over 9 | n/a |
| cross_parlays | 6-6 | +1.8u (+15.0%) over 12 | +1.41u (+11.7%) over 12 | n/a |

Gates: NFL prop Overs (yardage) paused; NFL receptions props paused; NFL passing-yard Unders paused; NFL longest completion Unders paused; NFL longest completion Overs paused; NFL spreads paused; NFL totals paused

## NHL
Updated 9.7 hours ago, odds from odds_api, credits left 129.

Prop plays with a closing price since 2026-11-12: 18 of 20, 17 at the same line (the only ones with a closing value) (closing pulls owed to alt lines: 2).

| Record | W-L | Hit | Units | Return | z |
|---|---|---|---|---|---|
| picks / ml | 233-297 | 44.0% | -67.05 | -12.7% | -3.07 |
| picks / pl | 280-250 | 52.8% | -37.33 | -7.0% | -1.71 |
| picks / total | 246-284 | 46.4% | -55.18 | -10.4% | -2.52 |
| prop_plays | 235-230 | 50.5% | -13.57 | -2.9% | -0.66 |
| by_type / prop / points|Under | 106-104 | 50.5% | -10.14 | -4.8% | -0.73 |
| by_type / prop / sog|Under | 102-95 | 51.8% | -1.01 | -0.5% | -0.07 |
| plays | 32-31 | 50.8% | 4.02 | 6.4% | 0.53 |
| by_type / prop / sog|Over | 22-14 | 61.1% | 4.78 | 13.3% | 0.84 |
| by_type / game / ml | 15-13 | 53.6% | 6.33 | 22.6% | 1.26 |
| by_type / game / total | 16-12 | 57.1% | 2.8 | 10.0% | 0.56 |
| by_type / prop / points|Over | 5-17 | 22.7% | -7.2 | -32.7% | -1.61 |
| edge | 6-12 | 33.3% | -4.9 | -27.2% | -1.21 |
| by_type / game / pl | 1-6 | 14.3% | -5.11 | -73.0% | -2.03 |
| alt_plays | 3-3 | 50.0% | -0.08 | -1.3% | -0.03 |
| alt_by_market / team_total | 3-3 | 50.0% | -0.08 | -1.3% | -0.03 |
| by_type / game / alt | 3-3 | 50.0% | -0.08 | -1.3% | -0.03 |

| Said vs hit | n | Said | Hit | Gap | z |
|---|---|---|---|---|---|
| calibration / sog | 17961 | 50.0% | 49.1% | -0.9 | -2.41 |
| calibration / goals | 17961 | 15.7% | 15.6% | -0.1 | -0.37 |
| calibration / assists | 17961 | 23.0% | 25.0% | +2.0 | 6.37 |
| calibration / points | 17961 | 33.4% | 35.6% | +2.2 | 6.25 |
| calibration / saves | 682 | 50.1% | 49.9% | -0.2 | -0.1 |
| alt (tickets) | 324 | 49.9% | 50.6% | +0.7 | 0.25 |
| alt_mix (tickets) | 316 | 49.6% | 50.0% | +0.4 | 0.14 |
| alt_ladder (tickets) | 129 | 58.2% | 62.8% | +4.6 | 1.06 |
| alt_hr (tickets) | 23 | 66.0% | 56.5% | -9.5 | -0.96 |
| alt_old (tickets) | 48 | 46.2% | 39.6% | -6.6 | -0.92 |
| cross_parlays (tickets) | 81 | 47.6% | 56.8% | +9.2 | 1.66 |
| cross_parlays (legs) | 243 | 78.1% | 82.7% | +4.6 | 1.73 |
| cross_parlays / by_style / spreads (tickets) | 40 | 47.5% | 55.0% | +7.5 | 0.95 |
| cross_parlays / by_style / mix (tickets) | 41 | 47.7% | 58.5% | +10.8 | 1.38 |

Parlay tickets in units (1 unit a ticket). Bet-at = the shortest price the page says to take, so it is the best case for following the page. Hard Rock's own same-game price isn't in the odds feed.

| Tickets | W-L | At bet-at price | At fair price | At Hard Rock's price |
|---|---|---|---|---|
| alt | 164-160 | +18.05u (+6.5%) over 276 | +5.03u (+1.6%) over 324 | n/a |
| alt_mix | 158-158 | +22.79u (+8.0%) over 286 | +3.18u (+1.0%) over 316 | n/a |
| alt_ladder | 81-48 | +19.97u (+15.5%) over 129 | +10.27u (+8.0%) over 129 | n/a |
| alt_hr | 13-10 | n/a | -3.1u (-13.5%) over 23 | n/a |
| alt_old | 19-29 | n/a | -6.7u (-14.0%) over 48 | n/a |
| cross_parlays | 46-35 | +18.93u (+23.4%) over 81 | +16.01u (+19.8%) over 81 | n/a |

Gates: NHL points props (Unders) paused; NHL edge parlays paused; NHL moneyline paused; NHL puck line paused; NHL totals paused; NHL shots on goal Overs active; NHL shots on goal Unders active; NHL goals Overs active; NHL assists Overs active; NHL assists Unders active

## NBA
Updated 10.3 hours ago, odds from odds_api, credits left 128.

Prop plays with a closing price since 2026-11-12: 1 of 1, 0 at the same line (the only ones with a closing value) (closing pulls owed to alt lines: 1).

| Record | W-L | Hit | Units | Return | z |
|---|---|---|---|---|---|
| picks / ml | 155-189 | 45.1% | -25.25 | -7.3% | -1.43 |
| picks / spread | 175-169 | 50.9% | -10.85 | -3.2% | -0.62 |
| picks / total | 165-179 | 48.0% | -29.32 | -8.5% | -1.66 |
| prop_plays | 40-36 | 52.6% | 0.67 | 0.9% | 0.08 |
| by_type / prop / pts|Under | 9-11 | 45.0% | -3.08 | -15.4% | -0.72 |
| by_type / prop / ast|Under | 4-8 | 33.3% | -4.36 | -36.4% | -1.33 |
| by_type / prop / pra|Under | 9-3 | 75.0% | 4.81 | 40.1% | 1.46 |
| by_type / prop / reb|Under | 8-2 | 80.0% | 5.54 | 55.4% | 1.84 |
| by_type / prop / fg3m|Under | 4-5 | 44.4% | -2.0 | -22.2% | -0.7 |
| plays | 0-8 | 0.0% | -8.0 | -100.0% | -2.98 |
| by_type / game / ml | 0-8 | 0.0% | -8.0 | -100.0% | -2.98 |
| edge | 3-3 | 50.0% | 2.78 | 46.3% | 1.19 |
| by_type / prop / fg3m|Over | 1-5 | 16.7% | -3.85 | -64.2% | -1.66 |

| Said vs hit | n | Said | Hit | Gap | z |
|---|---|---|---|---|---|
| calibration / pts | 7258 | 50.0% | 50.3% | +0.3 | 0.51 |
| calibration / reb | 7258 | 49.7% | 53.9% | +4.2 | 7.16 |
| calibration / ast | 7258 | 49.2% | 52.8% | +3.6 | 6.13 |
| calibration / fg3m | 7258 | 42.9% | 45.9% | +3.0 | 5.16 |
| calibration / pra | 7258 | 50.0% | 53.0% | +3.0 | 5.11 |
| alt (tickets) | 35 | 48.6% | 60.0% | +11.4 | 1.35 |
| alt / since_fix (tickets) | 6 | 48.5% | 66.7% | +18.2 | 0.89 |
| alt_mix (tickets) | 161 | 53.3% | 59.6% | +6.3 | 1.6 |
| alt_mix / since_fix (tickets) | 20 | 50.3% | 55.0% | +4.7 | 0.42 |
| cross_parlays (tickets) | 72 | 44.8% | 44.4% | -0.4 | -0.07 |
| cross_parlays (legs) | 216 | 76.6% | 76.9% | +0.3 | 0.1 |
| cross_parlays / by_style / spreads (tickets) | 36 | 44.9% | 52.8% | +7.9 | 0.95 |
| cross_parlays / by_style / mix (tickets) | 36 | 44.7% | 36.1% | -8.6 | -1.04 |

Parlay tickets in units (1 unit a ticket). Bet-at = the shortest price the page says to take, so it is the best case for following the page. Hard Rock's own same-game price isn't in the odds feed.

| Tickets | W-L | At bet-at price | At fair price | At Hard Rock's price |
|---|---|---|---|---|
| alt | 21-14 | +11.31u (+32.3%) over 35 | +8.29u (+23.7%) over 35 | n/a |
| alt_mix | 96-65 | +32.11u (+19.9%) over 161 | +19.47u (+12.1%) over 161 | n/a |
| cross_parlays | 32-40 | +1.54u (+2.1%) over 72 | -0.6u (-0.8%) over 72 | n/a |

Gates: NBA edge parlays active; NBA moneyline paused; NBA spreads paused; NBA totals paused; NBA points Overs active; NBA points Unders active; NBA rebounds Overs active; NBA rebounds Unders active; NBA assists Overs active; NBA assists Unders active; NBA threes Overs active; NBA threes Unders active; NBA pts+reb+ast Overs active; NBA pts+reb+ast Unders active

## CFB
Updated 21.6 hours ago, odds from odds_api, credits left 371.

Prop plays with a closing price since 2026-11-12: 32 of 49, 12 at the same line (the only ones with a closing value).

| Record | W-L | Hit | Units | Return | z |
|---|---|---|---|---|---|
| prop_plays | 135-105 | 56.2% | 13.54 | 5.6% | 0.91 |
| picks / total | 49-67 | 42.2% | -22.69 | -19.6% | -2.22 |
| picks / spread | 50-65 | 43.5% | -19.61 | -17.1% | -1.92 |
| picks / ml | 53-57 | 48.2% | -10.01 | -9.1% | -1.0 |
| plays | 19-22 | 46.3% | -4.98 | -12.1% | -0.82 |
| early_totals | 17-18 | 48.6% | -2.88 | -8.2% | -0.51 |

| Said vs hit | n | Said | Hit | Gap | z |
|---|---|---|---|---|---|
| calibration / pass_yds | 446 | 50.0% | 48.0% | -2.0 | -0.84 |
| calibration / pass_td | 446 | 49.0% | 48.7% | -0.3 | -0.13 |
| calibration / td | 1979 | 36.5% | 37.0% | +0.5 | 0.46 |
| calibration / rush_yds | 680 | 49.4% | 48.1% | -1.3 | -0.68 |
| calibration / rec | 1134 | 49.1% | 55.5% | +6.4 | 4.31 |
| calibration / rec_yds | 794 | 49.6% | 55.2% | +5.6 | 3.16 |
| alt (tickets) | 85 | 46.2% | 44.7% | -1.5 | -0.28 |
| teasers (legs) | 1044 | 65.7% | 66.9% | +1.2 | 0.82 |

Parlay tickets in units (1 unit a ticket). Bet-at = the shortest price the page says to take, so it is the best case for following the page. Hard Rock's own same-game price isn't in the odds feed.

| Tickets | W-L | At bet-at price | At fair price | At Hard Rock's price |
|---|---|---|---|---|
| alt | 38-47 | -3.97u (-10.7%) over 37 | -2.26u (-2.7%) over 85 | n/a |

Gates: CFB spreads paused; CFB totals paused; CFB moneyline paused

## Soccer
Updated 16.7 hours ago, odds from odds_api, credits left 156.

| Record | W-L | Hit | Units | Return | z |
|---|---|---|---|---|---|
| picks / 1x2 | 80-225 | 26.2% | -29.1 | -9.5% | -1.75 |
| picks / total | 151-154 | 49.5% | -26.93 | -8.8% | -1.62 |
| picks / btts | 170-135 | 55.7% | None | None% | None |
| picks / ah | 148-139 | 51.6% | -6.67 | -2.3% | -0.41 |
| picks / dnb | 153-70 | 68.6% | 0.0 | 0.0% | 0.0 |
| picks_by_league / champ / 1x2 | 35-98 | 26.3% | -26.68 | -20.1% | -2.44 |
| picks_by_league / champ / total | 58-75 | 43.6% | -23.87 | -17.9% | -2.18 |
| picks_by_league / champ / btts | 79-54 | 59.4% | None | None% | None |
| picks_by_league / champ / ah | 62-62 | 50.0% | 0.88 | 0.7% | 0.08 |
| picks_by_league / champ / dnb | 65-31 | 67.7% | 0.0 | 0.0% | 0.0 |
| picks_by_league / epl / 1x2 | 22-67 | 24.7% | -7.47 | -8.4% | -0.83 |
| picks_by_league / epl / total | 47-42 | 52.8% | -1.26 | -1.4% | -0.14 |
| picks_by_league / epl / btts | 47-42 | 52.8% | None | None% | None |
| picks_by_league / epl / ah | 46-39 | 54.1% | -2.7 | -3.2% | -0.31 |
| picks_by_league / laliga / 1x2 | 23-60 | 27.7% | 5.04 | 6.1% | 0.58 |
| picks_by_league / laliga / total | 46-37 | 55.4% | -1.8 | -2.2% | -0.21 |
| picks_by_league / laliga / btts | 44-39 | 53.0% | None | None% | None |
| picks_by_league / laliga / ah | 40-38 | 51.3% | -4.85 | -6.2% | -0.58 |
| picks_by_league / laliga / dnb | 47-18 | 72.3% | 0.0 | 0.0% | 0.0 |
| picks_by_league / epl / dnb | 41-21 | 66.1% | 0.0 | 0.0% | 0.0 |
| plays | 10-14 | 41.7% | 6.95 | 29.0% | 1.5 |
| rule | 7-13 | 35.0% | 5.03 | 25.2% | 1.19 |
| by_type / 1x2 | 6-13 | 31.6% | 4.15 | 21.8% | 1.0 |
| by_league / champ | 7-7 | 50.0% | 2.95 | 21.1% | 0.83 |
| by_league / laliga | 2-6 | 25.0% | 1.0 | 12.5% | 0.37 |
| by_type / ah | 4-1 | 80.0% | 2.8 | 56.1% | 1.32 |

| Said vs hit | n | Said | Hit | Gap | z |
|---|---|---|---|---|---|
| calibration / goal | 7193 | 10.0% | 9.5% | -0.5 | -1.41 |
| calibration / sot1 | 7193 | 26.6% | 26.0% | -0.6 | -1.15 |
| calibration / sot2 | 7193 | 5.9% | 6.4% | +0.5 | 1.8 |
| alt_parlays (tickets) | 178 | 47.8% | 50.0% | +2.2 | 0.59 |
| alt_parlays (legs) | 534 | 74.5% | 75.5% | +1.0 | 0.53 |
| cross_parlays (tickets) | 40 | 50.6% | 52.5% | +1.9 | 0.24 |
| cross_parlays (legs) | 120 | 79.7% | 84.2% | +4.5 | 1.23 |
| cross_parlays / by_style / spreads (tickets) | 19 | 51.2% | 47.4% | -3.8 | -0.33 |
| cross_parlays / by_style / mix (tickets) | 21 | 50.0% | 57.1% | +7.1 | 0.65 |

Parlay tickets in units (1 unit a ticket). Bet-at = the shortest price the page says to take, so it is the best case for following the page. Hard Rock's own same-game price isn't in the odds feed.

| Tickets | W-L | At bet-at price | At fair price | At Hard Rock's price |
|---|---|---|---|---|
| alt_parlays | 89-89 | +18.22u (+11.5%) over 158 | +7.63u (+4.3%) over 178 | n/a |
| cross_parlays | 21-19 | +2.56u (+6.4%) over 40 | +1.29u (+3.2%) over 40 | -2.0u (-100.0%) over 2 |

Gates: Soccer match result paused; Soccer Asian handicap paused; Soccer totals paused
