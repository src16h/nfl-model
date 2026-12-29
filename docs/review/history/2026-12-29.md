# Weekly model review, 2026-12-29

Flags first (high, then medium, then info). Every number is a graded record from the site's own data.

| Level | Sport | What | Why |
|---|---|---|---|
| high | CFB | losing: picks / total | 49-67, -22.69u, -19.6% (z -2.22) |
| high | CFB | said vs hit: calibration / rec | said 49.1%, hit 55.2% over 1162 (z 4.16) |
| high | CFB | said vs hit: calibration / rec_yds | said 49.6%, hit 55.0% over 811 (z 3.08) |
| high | NHL | losing: picks / ml | 249-321, -71.6u, -12.6% (z -3.16) |
| high | NHL | losing: picks / total | 265-305, -59.38u, -10.4% (z -2.62) |
| high | Soccer | losing: picks_by_league / champ / total | 64-81, -24.12u, -16.6% (z -2.11) |
| medium | CFB | losing: picks / spread | 50-65, -19.61u, -17.1% (z -1.92) |
| medium | CFB | losing: picks / ml | 53-57, -10.01u, -9.1% (z -1.0) |
| medium | CFB | losing: early_totals | 17-18, -2.88u, -8.2% (z -0.51) |
| medium | CFB | losing: plays | 19-22, -4.98u, -12.1% (z -0.82) |
| medium | CFB | parlays losing even at the bet-at price: alt | 14-23, -3.97u (-10.7%) at the shortest price the page says to take |
| medium | NBA | odds credits low | 45 left this month |
| medium | NBA | said vs hit: alt (tickets) | said 48.6%, hit 60.0% over 40 (z 1.44) |
| medium | NBA | said vs hit: cross_parlays / by_style / spreads (tickets) | said 44.9%, hit 53.5% over 43 (z 1.13) |
| medium | NBA | said vs hit: cross_parlays / by_style / mix (tickets) | said 44.7%, hit 34.9% over 43 (z -1.29) |
| medium | NBA | diagnosed: pts Unders | plays 9-11 (-15.4%); top cause: Projection bias: results ran 1.52 above the model's middle number on 2827 pts props, while the book's line missed by only +0.25. The model's |
| medium | NFL | odds credits low | 28 left this month |
| medium | NFL | said vs hit: tds / Anytime TD / bins / 5 | said 69.6%, hit 80.6% over 31 (z 1.33) |
| medium | NFL | diagnosed: pass_yds Overs | plays 3-3 (-5.2%); top cause: Overconfidence: the model gave the bet side 67.8% and it hit 54.4% over 136. Shrink this prop type's chance toward the book's (betrules real |
| medium | NFL | diagnosed: pass_yds Unders | plays 3-2 (13.9%); top cause: Overconfidence: the model gave the bet side 61.5% and it hit 44.5% over 119. Shrink this prop type's chance toward the book's (betrules real |
| medium | NFL | diagnosed: rec Overs | plays 8-17 (-34.7%); top cause: Overconfidence: the model gave the bet side 52.3% and it hit 32.0% over 25. Shrink this prop type's chance toward the book's (betrules reali |
| medium | NFL | diagnosed: rec Unders | plays 10-11 (-13.7%); top cause: Role / volume: lines over 2.5 did much worse (30.0% vs 63.6%). High lines are stars the market prices sharply; the model adds little there. |
| medium | NFL | diagnosed: rec_yds Overs | plays 21-18 (2.0%); top cause: No flaw found, and the plays are at break-even or better. If this type is paused, the gate's shadow record decides when it comes back (40+ g |
| medium | NFL | diagnosed: rush_yds Overs | plays 2-4 (-37.5%); top cause: Overconfidence: the model gave the bet side 70.6% and it hit 44.9% over 385. Shrink this prop type's chance toward the book's (betrules real |
| medium | NHL | odds credits low | 51 left this month |
| medium | NHL | said vs hit: alt_hr (tickets) | said 66.0%, hit 56.5% over 23 (z -0.96) |
| medium | NHL | said vs hit: cross_parlays (tickets) | said 47.6%, hit 55.6% over 90 (z 1.52) |
| medium | NHL | said vs hit: cross_parlays / by_style / mix (tickets) | said 47.7%, hit 56.5% over 46 (z 1.19) |
| medium | NHL | diagnosed: points Overs | plays 5-17 (-32.7%); top cause: No single cause stands out: the losses look like the model having no edge on this prop type rather than one fixable flaw. Keep it paused (sh |
| medium | NHL | diagnosed: points Unders | plays 106-104 (-4.8%); top cause: Overconfidence: the model gave the bet side 55.7% and it hit 34.2% over 38. Shrink this prop type's chance toward the book's (betrules reali |
| medium | Soccer | odds credits low | 50 left this month |
| medium | Soccer | losing: picks / 1x2 | 87-242, -30.55u, -9.3% (z -1.77) |
| medium | Soccer | losing: picks / total | 163-166, -28.47u, -8.7% (z -1.65) |
| medium | Soccer | losing: picks_by_league / epl / 1x2 | 24-76, -11.82u, -11.8% (z -1.24) |
| medium | Soccer | losing: picks_by_league / champ / 1x2 | 40-105, -22.78u, -15.7% (z -1.99) |
| medium | Soccer | said vs hit: cross_parlays / by_style / mix (tickets) | said 50.2%, hit 60.9% over 23 (z 1.03) |
| info | NFL | winning: alt_plays | 13-34, +10.87u, +23.1% (z 1.67) |

## Drawdowns and baselines

Every bet record in betting order (worst drop from a high point, longest losing run), and the model next to a dumb baseline on the same games. A record only counts as an edge if it beats the baseline.

| Sport | Record | Bets | Units | Return | Max drawdown | Longest losing run |
|---|---|---|---|---|---|---|
| NFL | game plays | 9 | -4.14 | -46.0% | -4.14u | 3 |
| NFL | prop plays | 161 | -0.03 | -0.0% | -21.51u | 7 |
| NHL | game plays (recent list only) | 60 | +7.02 | 11.7% | -8.0u | 8 |
| NHL | prop plays | 465 | -13.57 | -2.9% | -36.07u | 6 |
| NBA | game plays | 8 | -8.0 | -100.0% | -8.0u | 8 |
| NBA | prop plays | 77 | +1.41 | 1.8% | -10.89u | 6 |
| CFB | game plays | 41 | -4.98 | -12.1% | -7.14u | 6 |
| CFB | prop plays | 240 | +13.54 | 5.6% | -15.93u | 6 |
| Soccer | game plays | 24 | +6.95 | 29.0% | -4.0u | 4 |

| Sport | What | Model | Baseline |
|---|---|---|---|
| NFL | moneyline leans | 174 bets, +12.74u (7.3%) | always the favorite: 174 bets, +1.3u (0.7%) |
| NFL | prop plays | 161 bets, -0.03u (-0.0%) | every lean of the same types: 3668 bets, -188.78u (-5.1%) |
| NHL | moneyline leans | 555 bets, -71.6u (-12.9%) | always the favorite: 555 bets, +1.25u (0.2%) |
| NHL | moneyline plays | 23 bets, +4.47u (19.4%) | always the favorite: 23 bets, -3.02u (-13.1%) |
| NHL | prop plays | 465 bets, -13.57u (-2.9%) | every lean of the same types: 8293 bets, -273.61u (-3.3%) |
| NBA | moneyline leans | 400 bets, -24.44u (-6.1%) | always the favorite: 400 bets, -20.78u (-5.2%) |
| NBA | moneyline plays | 3 bets, -3.0u (-100.0%) | always the favorite: 3 bets, +0.38u (12.8%) |
| NBA | prop plays | 77 bets, +1.41u (1.8%) | every lean of the same types: 3821 bets, -115.83u (-3.0%) |
| CFB | moneyline leans | 255 bets, -18.52u (-7.3%) | always the favorite: 255 bets, -21.31u (-8.4%) |
| CFB | moneyline plays | 2 bets, -2.0u (-100.0%) | always the favorite: 2 bets, +0.13u (6.7%) |
| CFB | prop plays | 240 bets, +13.54u (5.6%) | every lean of the same types: 2184 bets, -110.41u (-5.1%) |
| Soccer | moneyline leans | 320 bets, -30.55u (-9.5%) | always the favorite: 320 bets, -23.64u (-7.4%) |
| Soccer | moneyline plays | 4 bets, -0.4u (-10.0%) | always the favorite: 4 bets, +1.31u (32.8%) |

### Scheduled runs: how late each slot started (last 7 days)

First run of the workflow after each cron time (the Clock's dispatch, or a backup cron run). "Backups that ran" are late cron runs the guard let through: they re-run a covered slot and spend credits.

| Workflow | Slots | Median delay | Worst | Missed slots | Backups that ran |
|---|---|---|---|---|---|
| cfb.yml | 14 | 0 min | 0 min | 0 | 0 |
| nba.yml | 28 | 0 min | 0 min | 0 | 0 |
| nhl.yml | 28 | 0 min | 0 min | 0 | 1 (12-23 02:16) |
| review.yml | 1 | 0 min | 0 min | 0 | 0 |
| soccer.yml | 20 | 0 min | 0 min | 0 | 0 |
| weekly.yml | 15 | 0 min | 0 min | 0 | 0 |


## Prop diagnoses
Every prop type that is losing (20+ plays, -8% or worse) or paused, with what's driving it.

### NFL pass_yds Overs
Plays 3-3 (-0.31u, -5.2%); every Over lean 74-62 (2.4%). Checks use every lean on this side (too few plays).

**Likely causes, most likely first:**
1. Overconfidence: the model gave the bet side 67.8% and it hit 54.4% over 136. Shrink this prop type's chance toward the book's (betrules realization k) or raise its edge bar.

<details><summary>All checks</summary>

```
{
 "projection": {
  "n": 255,
  "actual_minus_model": -5.08,
  "actual_minus_line": 2.38,
  "over_rate_at_fair": 49.8,
  "over_rate_z": -0.06
 },
 "calibration_p_raw": {
  "n": 136,
  "said": 67.8,
  "hit": 54.4
 },
 "book_said": {
  "n": 136,
  "book": 50.0,
  "hit": 54.4
 },
 "by_edge": [
  {
   "edge": "4-8",
   "n": 28,
   "w": 16,
   "l": 12,
   "pct": 57.1,
   "units": 2.07,
   "roi": 7.4
  },
  {
   "edge": "8-+",
   "n": 108,
   "w": 58,
   "l": 50,
   "pct": 53.7,
   "units": 1.14,
   "roi": 1.1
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
   "n": 136,
   "w": 74,
   "l": 62,
   "pct": 54.4,
   "units": 3.21,
   "roi": 2.4
  }
 },
 "price": {
  "avg_breakeven": 53.1,
  "hit": 54.4,
  "heavy_juice_share": 0.0
 },
 "line_size": {
  "<= 205.5": {
   "n": 72,
   "w": 40,
   "l": 32,
   "pct": 55.6,
   "units": 3.16,
   "roi": 4.4
  },
  "> 205.5": {
   "n": 64,
   "w": 34,
   "l": 30,
   "pct": 53.1,
   "units": 0.06,
   "roi": 0.1
  }
 },
 "zeros": {
  "n": 2,
  "of": 136,
  "share": 1.5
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
   "date": "w15",
   "n": 14,
   "w": 8,
   "l": 6,
   "pct": 57.1,
   "units": 0.96,
   "roi": 6.8
  },
  {
   "date": "w09",
   "n": 13,
   "w": 2,
   "l": 11,
   "pct": 15.4,
   "units": -9.2,
   "roi": -70.8
  }
 ],
 "trend": {
  "early": {
   "n": 70,
   "w": 34,
   "l": 36,
   "pct": 48.6,
   "units": -5.59,
   "roi": -8.0
  },
  "recent": {
   "n": 66,
   "w": 40,
   "l": 26,
   "pct": 60.6,
   "units": 8.81,
   "roi": 13.3
  }
 }
}
```
</details>

### NFL pass_yds Unders
Plays 3-2 (+0.69u, 13.9%); every Under lean 53-66 (-16.3%). Checks use every lean on this side (too few plays).

**Likely causes, most likely first:**
1. Overconfidence: the model gave the bet side 61.5% and it hit 44.5% over 119. Shrink this prop type's chance toward the book's (betrules realization k) or raise its edge bar.
2. Bigger edges did worse (36.7% at 8+ points vs 60% below): big gaps from the book usually mean news the model can't see (injury, role, lineup). Cap the edge for pass_yds lower.

<details><summary>All checks</summary>

```
{
 "projection": {
  "n": 255,
  "actual_minus_model": -5.08,
  "actual_minus_line": 2.38,
  "over_rate_at_fair": 49.8,
  "over_rate_z": -0.06
 },
 "calibration_p_raw": {
  "n": 119,
  "said": 61.5,
  "hit": 44.5
 },
 "book_said": {
  "n": 119,
  "book": 50.0,
  "hit": 44.5
 },
 "by_edge": [
  {
   "edge": "4-8",
   "n": 40,
   "w": 24,
   "l": 16,
   "pct": 60.0,
   "units": 5.12,
   "roi": 12.8
  },
  {
   "edge": "8-+",
   "n": 79,
   "w": 29,
   "l": 50,
   "pct": 36.7,
   "units": -24.46,
   "roi": -31.0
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
   "n": 119,
   "w": 53,
   "l": 66,
   "pct": 44.5,
   "units": -19.34,
   "roi": -16.3
  }
 },
 "price": {
  "avg_breakeven": 53.2,
  "hit": 44.5,
  "heavy_juice_share": 0.0
 },
 "line_size": {
  "<= 243.5": {
   "n": 61,
   "w": 30,
   "l": 31,
   "pct": 49.2,
   "units": -4.59,
   "roi": -7.5
  },
  "> 243.5": {
   "n": 58,
   "w": 23,
   "l": 35,
   "pct": 39.7,
   "units": -14.76,
   "roi": -25.4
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
   "n": 57,
   "w": 24,
   "l": 33,
   "pct": 42.1,
   "units": -11.56,
   "roi": -20.3
  },
  "recent": {
   "n": 62,
   "w": 29,
   "l": 33,
   "pct": 46.8,
   "units": -7.78,
   "roi": -12.6
  }
 }
}
```
</details>

### NFL rec Overs
Plays 8-17 (-8.68u, -34.7%); every Over lean 290-319 (-6.2%). Checks use plays.

**Likely causes, most likely first:**
1. Overconfidence: the model gave the bet side 52.3% and it hit 32.0% over 25. Shrink this prop type's chance toward the book's (betrules realization k) or raise its edge bar.

<details><summary>All checks</summary>

```
{
 "projection": {
  "n": 1337,
  "actual_minus_model": 0.36,
  "actual_minus_line": 0.07,
  "over_rate_at_fair": 56.2,
  "over_rate_z": 4.09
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
   "n": 609,
   "w": 290,
   "l": 319,
   "pct": 47.6,
   "units": -37.73,
   "roi": -6.2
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
Plays 10-11 (-2.87u, -13.7%); every Under lean 382-346 (-1.8%). Checks use plays.

**Likely causes, most likely first:**
1. Role / volume: lines over 2.5 did much worse (30.0% vs 63.6%). High lines are stars the market prices sharply; the model adds little there.
2. Projection bias: results ran 0.36 above the model's middle number on 1337 rec props, while the book's line missed by only +0.07. The model's level for rec is off; shift it up (or let the prop bias correction learn faster).

<details><summary>All checks</summary>

```
{
 "projection": {
  "n": 1337,
  "actual_minus_model": 0.36,
  "actual_minus_line": 0.07,
  "over_rate_at_fair": 56.2,
  "over_rate_z": 4.09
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
   "n": 728,
   "w": 382,
   "l": 346,
   "pct": 52.5,
   "units": -12.76,
   "roi": -1.8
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
Plays 21-18 (+0.78u, 2.0%); every Over lean 312-320 (-7.1%). Checks use plays.

**Likely causes, most likely first:**
1. No flaw found, and the plays are at break-even or better. If this type is paused, the gate's shadow record decides when it comes back (40+ graded over 3+ weeks, positive return, closing value not negative).

<details><summary>All checks</summary>

```
{
 "projection": {
  "n": 1362,
  "actual_minus_model": 6.81,
  "actual_minus_line": 4.58,
  "over_rate_at_fair": 52.5,
  "over_rate_z": 1.84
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
   "n": 632,
   "w": 312,
   "l": 320,
   "pct": 49.4,
   "units": -45.13,
   "roi": -7.1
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
Plays 2-4 (-2.25u, -37.5%); every Over lean 173-212 (-15.2%). Checks use every lean on this side (too few plays).

**Likely causes, most likely first:**
1. Overconfidence: the model gave the bet side 70.6% and it hit 44.9% over 385. Shrink this prop type's chance toward the book's (betrules realization k) or raise its edge bar.

<details><summary>All checks</summary>

```
{
 "projection": {
  "n": 714,
  "actual_minus_model": 2.28,
  "actual_minus_line": 3.89,
  "over_rate_at_fair": 43.2,
  "over_rate_z": -3.63
 },
 "calibration_p_raw": {
  "n": 385,
  "said": 70.6,
  "hit": 44.9
 },
 "book_said": {
  "n": 385,
  "book": 49.8,
  "hit": 44.9
 },
 "by_edge": [
  {
   "edge": "4-8",
   "n": 64,
   "w": 23,
   "l": 41,
   "pct": 35.9,
   "units": -20.65,
   "roi": -32.3
  },
  {
   "edge": "8-+",
   "n": 321,
   "w": 150,
   "l": 171,
   "pct": 46.7,
   "units": -38.06,
   "roi": -11.9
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
   "n": 385,
   "w": 173,
   "l": 212,
   "pct": 44.9,
   "units": -58.71,
   "roi": -15.2
  }
 },
 "price": {
  "avg_breakeven": 53.0,
  "hit": 44.9,
  "heavy_juice_share": 0.0
 },
 "line_size": {
  "<= 15.5": {
   "n": 193,
   "w": 84,
   "l": 109,
   "pct": 43.5,
   "units": -34.49,
   "roi": -17.9
  },
  "> 15.5": {
   "n": 192,
   "w": 89,
   "l": 103,
   "pct": 46.4,
   "units": -24.21,
   "roi": -12.6
  }
 },
 "zeros": {
  "n": 33,
  "of": 354,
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
   "n": 207,
   "w": 90,
   "l": 117,
   "pct": 43.5,
   "units": -36.45,
   "roi": -17.6
  },
  "recent": {
   "n": 178,
   "w": 83,
   "l": 95,
   "pct": 46.6,
   "units": -22.25,
   "roi": -12.5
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
Plays 9-11 (-3.08u, -15.4%); every Under lean 1067-952 (-1.1%). Checks use plays.

**Likely causes, most likely first:**
1. Projection bias: results ran 1.52 above the model's middle number on 2827 pts props, while the book's line missed by only +0.25. The model's level for pts is off; shift it up (or let the prop bias correction learn faster).

<details><summary>All checks</summary>

```
{
 "projection": {
  "n": 2827,
  "actual_minus_model": 1.52,
  "actual_minus_line": 0.25,
  "over_rate_at_fair": 54.7,
  "over_rate_z": 5.02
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
   "n": 2019,
   "w": 1067,
   "l": 952,
   "pct": 52.8,
   "units": -22.77,
   "roi": -1.1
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
Updated 4.9 hours ago, odds from odds_api, credits left 28.

| Record | W-L | Hit | Units | Return | z |
|---|---|---|---|---|---|
| live_record / picks / total | 105-87 | 54.7% | 8.45 | 4.4% | 0.64 |
| live_record / picks / moneyline | 118-72 | 62.1% | 12.74 | 6.7% | 0.97 |
| live_record / picks / spread | 98-84 | 53.8% | 5.09 | 2.8% | 0.4 |
| plays_record / props | 85-76 | 52.8% | -0.03 | -0.0% | -0.0 |
| alt_plays | 13-34 | 27.7% | 10.87 | 23.1% | 1.67 |
| alt_plays / by_market / spread | 8-31 | 20.5% | 5.28 | 13.6% | 0.89 |
| live_record / picks_by_week / 4 / total | 6-10 | 37.5% | -4.55 | -28.4% | -1.2 |
| live_record / picks_by_week / 4 / moneyline | 9-7 | 56.2% | None | None% | None |
| live_record / picks_by_week / 12 / total | 10-6 | 62.5% | 3.09 | 19.3% | 0.81 |
| live_record / picks_by_week / 12 / moneyline | 9-7 | 56.2% | -1.91 | -11.9% | -0.5 |
| live_record / picks_by_week / 15 / spread | 10-6 | 62.5% | 3.09 | 19.3% | 0.81 |
| live_record / picks_by_week / 15 / total | 8-8 | 50.0% | -0.73 | -4.6% | -0.19 |
| live_record / picks_by_week / 16 / total | 6-10 | 37.5% | -4.55 | -28.4% | -1.2 |
| live_record / picks_by_week / 16 / moneyline | 9-7 | 56.2% | -2.28 | -14.2% | -0.6 |
| live_record / picks_by_week / 5 / total | 8-7 | 53.3% | 0.27 | 1.8% | 0.07 |
| live_record / picks_by_week / 9 / total | 5-10 | 33.3% | -5.45 | -36.3% | -1.48 |
| live_record / picks_by_week / 9 / moneyline | 12-3 | 80.0% | 2.22 | 14.8% | 0.6 |
| live_record / picks_by_week / 12 / spread | 6-9 | 40.0% | -3.55 | -23.7% | -0.96 |
| live_record / picks_by_week / 14 / total | 10-5 | 66.7% | 4.09 | 27.3% | 1.11 |
| live_record / picks_by_week / 14 / moneyline | 7-8 | 46.7% | -2.75 | -18.3% | -0.75 |
| live_record / picks_by_week / 15 / moneyline | 9-6 | 60.0% | 8.28 | 55.2% | 2.25 |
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

| Said vs hit | n | Said | Hit | Gap | z |
|---|---|---|---|---|---|
| tds / Anytime TD | 2888 | 23.6% | 24.5% | +0.9 | 1.14 |
| tds / Anytime TD / bins / 0 | 383 | 6.3% | 9.9% | +3.6 | 2.9 |
| tds / Anytime TD / bins / 1 | 964 | 15.1% | 15.2% | +0.1 | 0.09 |
| tds / Anytime TD / bins / 2 | 1011 | 26.5% | 27.5% | +1.0 | 0.72 |
| tds / Anytime TD / bins / 3 | 382 | 41.2% | 39.8% | -1.4 | -0.56 |
| tds / Anytime TD / bins / 4 | 117 | 56.1% | 58.1% | +2.0 | 0.44 |
| tds / Anytime TD / bins / 5 | 31 | 69.6% | 80.6% | +11.0 | 1.33 |
| tds / 2+ TDs | 2650 | 4.6% | 3.8% | -0.8 | -1.97 |
| tds / 2+ TDs / bins / 0 | 2323 | 2.8% | 2.2% | -0.6 | -1.75 |
| tds / 2+ TDs / bins / 1 | 245 | 13.6% | 11.4% | -2.2 | -1.0 |
| tds / 2+ TDs / bins / 2 | 73 | 25.8% | 26.0% | +0.2 | 0.04 |
| tds / 2+ TDs / bins / 3 | 9 | 40.1% | 22.2% | -17.9 | -1.1 |
| combos / QB + WR1 overs | 333 | 31.5% | 32.7% | +1.2 | 0.47 |
| combos / QB over + opponent team total over | 338 | 25.4% | 25.1% | -0.3 | -0.13 |
| combos / QB over + team covers | 322 | 27.7% | 28.6% | +0.9 | 0.36 |
| combos / QB over + team total over | 338 | 29.6% | 29.9% | +0.3 | 0.12 |
| combos / RB1 anytime TD + team wins | 341 | 28.6% | 30.2% | +1.6 | 0.65 |
| combos / RB1 rush over + team wins | 341 | 26.8% | 24.9% | -1.9 | -0.79 |
| combos / WR1 over + team total over | 347 | 26.2% | 24.2% | -2.0 | -0.85 |
| combos / team total over + game over | 352 | 37.4% | 37.5% | +0.1 | 0.04 |
| combo_total | 2712 | 29.2% | 29.2% | +0.0 | 0.0 |
| alt_parlays (tickets) | 125 | 49.2% | 44.8% | -4.4 | -0.98 |
| alt_parlays (legs) | 438 | 81.5% | 78.1% | -3.4 | -1.83 |
| alt_parlays / by_v / 1 (tickets) | 39 | 46.3% | 38.5% | -7.8 | -0.98 |
| alt_parlays / by_v / 2 (tickets) | 86 | 50.5% | 47.7% | -2.8 | -0.52 |
| alt_mix (tickets) | 61 | 51.3% | 49.2% | -2.1 | -0.33 |
| alt_mix / by_v / 1 (tickets) | 9 | 47.1% | 44.4% | -2.7 | -0.16 |
| alt_mix / by_v / 2 (tickets) | 52 | 52.1% | 50.0% | -2.1 | -0.3 |
| alt_ladder (tickets) | 12 | 58.1% | 75.0% | +16.9 | 1.19 |
| alt_leg_types / QB passing yards Over | 116 | 73.4% | 69.8% | -3.6 | -0.88 |
| alt_leg_types / RB rushing yards Over | 168 | 76.7% | 81.0% | +4.3 | 1.32 |
| alt_leg_types / TE receiving yards Over | 62 | 75.6% | 75.8% | +0.2 | 0.04 |
| alt_leg_types / Receptions Under (any position) | 496 | 83.6% | 78.8% | -4.8 | -2.89 |
| alt_leg_types / WR receiving yards Over | 241 | 75.1% | 77.2% | +2.1 | 0.75 |
| alt_leg_types / Receptions Over (any position) | 172 | 76.2% | 83.1% | +6.9 | 2.12 |
| teasers (legs) | 764 | 68.5% | 69.6% | +1.1 | 0.65 |
| weather / overs (tickets) | 213 | 48.0% | 40.8% | -7.2 | -2.1 |
| cross_parlays (tickets) | 12 | 44.9% | 50.0% | +5.1 | 0.36 |
| cross_parlays (legs) | 36 | 76.6% | 80.6% | +4.0 | 0.57 |
| cross_parlays / by_style / spreads (tickets) | 6 | 44.8% | 50.0% | +5.2 | 0.26 |
| cross_parlays / by_style / mix (tickets) | 6 | 44.9% | 50.0% | +5.1 | 0.25 |

Parlay tickets in units (1 unit a ticket). Bet-at = the shortest price the page says to take, so it is the best case for following the page. Hard Rock's own same-game price isn't in the odds feed.

| Tickets | W-L | At bet-at price | At fair price | At Hard Rock's price |
|---|---|---|---|---|
| alt_parlays | 56-69 | +2.23u (+2.6%) over 86 | -9.84u (-7.9%) over 125 | n/a |
| alt_mix | 30-31 | +2.71u (+5.2%) over 52 | -1.39u (-2.3%) over 61 | n/a |
| alt_ladder | 9-3 | +4.25u (+35.5%) over 12 | +3.19u (+26.6%) over 12 | n/a |
| cross_parlays | 6-6 | +1.8u (+15.0%) over 12 | +1.41u (+11.7%) over 12 | n/a |

Gates: NFL prop Overs (yardage) paused; NFL receptions props paused; NFL passing-yard Unders paused; NFL longest completion Unders paused; NFL longest completion Overs paused; NFL spreads paused; NFL totals paused

## NHL
Updated 1.8 hours ago, odds from odds_api, credits left 51.

Prop plays with a closing price since 2026-11-12: 18 of 20, 17 at the same line (the only ones with a closing value).

| Record | W-L | Hit | Units | Return | z |
|---|---|---|---|---|---|
| picks / ml | 249-321 | 43.7% | -71.6 | -12.6% | -3.16 |
| picks / pl | 305-265 | 53.5% | -35.9 | -6.3% | -1.58 |
| picks / total | 265-305 | 46.5% | -59.38 | -10.4% | -2.62 |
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
| calibration / sog | 19338 | 50.0% | 49.1% | -0.9 | -2.5 |
| calibration / goals | 19338 | 15.7% | 15.6% | -0.1 | -0.38 |
| calibration / assists | 19338 | 23.0% | 25.0% | +2.0 | 6.61 |
| calibration / points | 19338 | 33.4% | 35.7% | +2.3 | 6.78 |
| calibration / saves | 734 | 50.1% | 49.6% | -0.5 | -0.27 |
| alt (tickets) | 348 | 49.9% | 49.7% | -0.2 | -0.07 |
| alt_mix (tickets) | 339 | 49.6% | 50.7% | +1.1 | 0.41 |
| alt_ladder (tickets) | 145 | 58.3% | 64.1% | +5.8 | 1.42 |
| alt_hr (tickets) | 23 | 66.0% | 56.5% | -9.5 | -0.96 |
| alt_old (tickets) | 48 | 46.2% | 39.6% | -6.6 | -0.92 |
| cross_parlays (tickets) | 90 | 47.6% | 55.6% | +8.0 | 1.52 |
| cross_parlays (legs) | 270 | 78.1% | 81.9% | +3.8 | 1.51 |
| cross_parlays / by_style / spreads (tickets) | 44 | 47.6% | 54.5% | +6.9 | 0.92 |
| cross_parlays / by_style / mix (tickets) | 46 | 47.7% | 56.5% | +8.8 | 1.19 |

Parlay tickets in units (1 unit a ticket). Bet-at = the shortest price the page says to take, so it is the best case for following the page. Hard Rock's own same-game price isn't in the odds feed.

| Tickets | W-L | At bet-at price | At fair price | At Hard Rock's price |
|---|---|---|---|---|
| alt | 173-175 | +13.31u (+4.4%) over 300 | -0.97u (-0.3%) over 348 | n/a |
| alt_mix | 172-167 | +30.01u (+9.7%) over 309 | +8.43u (+2.5%) over 339 | n/a |
| alt_ladder | 93-52 | +25.79u (+17.8%) over 145 | +14.67u (+10.1%) over 145 | n/a |
| alt_hr | 13-10 | n/a | -3.1u (-13.5%) over 23 | n/a |
| alt_old | 19-29 | n/a | -6.7u (-14.0%) over 48 | n/a |
| cross_parlays | 50-40 | +18.8u (+20.9%) over 90 | +15.62u (+17.4%) over 90 | n/a |

Gates: NHL points props (Unders) paused; NHL edge parlays paused; NHL moneyline paused; NHL puck line paused; NHL totals paused; NHL shots on goal Overs active; NHL shots on goal Unders active; NHL goals Overs active; NHL assists Overs active; NHL assists Unders active

## NBA
Updated 1.7 hours ago, odds from odds_api, credits left 45.

Prop plays with a closing price since 2026-11-12: 2 of 2, 1 at the same line (the only ones with a closing value).

| Record | W-L | Hit | Units | Return | z |
|---|---|---|---|---|---|
| picks / ml | 180-221 | 44.9% | -24.44 | -6.1% | -1.28 |
| picks / spread | 201-200 | 50.1% | -18.06 | -4.5% | -0.95 |
| picks / total | 195-206 | 48.6% | -29.14 | -7.3% | -1.53 |
| prop_plays | 41-36 | 53.2% | 1.41 | 1.8% | 0.17 |
| by_type / prop / pts|Under | 9-11 | 45.0% | -3.08 | -15.4% | -0.72 |
| by_type / prop / ast|Under | 5-8 | 38.5% | -3.62 | -27.9% | -1.06 |
| by_type / prop / pra|Under | 9-3 | 75.0% | 4.81 | 40.1% | 1.46 |
| by_type / prop / reb|Under | 8-2 | 80.0% | 5.54 | 55.4% | 1.84 |
| by_type / prop / fg3m|Under | 4-5 | 44.4% | -2.0 | -22.2% | -0.7 |
| plays | 0-8 | 0.0% | -8.0 | -100.0% | -2.98 |
| by_type / game / ml | 0-8 | 0.0% | -8.0 | -100.0% | -2.98 |
| edge | 3-3 | 50.0% | 2.78 | 46.3% | 1.19 |
| by_type / prop / fg3m|Over | 1-5 | 16.7% | -3.85 | -64.2% | -1.66 |

| Said vs hit | n | Said | Hit | Gap | z |
|---|---|---|---|---|---|
| calibration / pts | 8466 | 50.0% | 49.5% | -0.5 | -0.92 |
| calibration / reb | 8466 | 49.7% | 53.0% | +3.3 | 6.07 |
| calibration / ast | 8466 | 49.2% | 52.2% | +3.0 | 5.52 |
| calibration / fg3m | 8466 | 42.9% | 45.4% | +2.5 | 4.65 |
| calibration / pra | 8466 | 50.0% | 51.9% | +1.9 | 3.5 |
| alt (tickets) | 40 | 48.6% | 60.0% | +11.4 | 1.44 |
| alt / since_fix (tickets) | 11 | 48.7% | 63.6% | +14.9 | 0.99 |
| alt_mix (tickets) | 178 | 53.2% | 59.0% | +5.8 | 1.55 |
| alt_mix / since_fix (tickets) | 37 | 51.2% | 54.1% | +2.9 | 0.35 |
| cross_parlays (tickets) | 86 | 44.8% | 44.2% | -0.6 | -0.11 |
| cross_parlays (legs) | 258 | 76.6% | 77.5% | +0.9 | 0.34 |
| cross_parlays / by_style / spreads (tickets) | 43 | 44.9% | 53.5% | +8.6 | 1.13 |
| cross_parlays / by_style / mix (tickets) | 43 | 44.7% | 34.9% | -9.8 | -1.29 |

Parlay tickets in units (1 unit a ticket). Bet-at = the shortest price the page says to take, so it is the best case for following the page. Hard Rock's own same-game price isn't in the odds feed.

| Tickets | W-L | At bet-at price | At fair price | At Hard Rock's price |
|---|---|---|---|---|
| alt | 24-16 | +12.98u (+32.5%) over 40 | +9.51u (+23.8%) over 40 | n/a |
| alt_mix | 105-73 | +33.44u (+18.8%) over 178 | +19.58u (+11.0%) over 178 | n/a |
| cross_parlays | 38-48 | +1.31u (+1.5%) over 86 | -1.22u (-1.4%) over 86 | n/a |

Gates: NBA edge parlays active; NBA moneyline paused; NBA spreads paused; NBA totals paused; NBA points Overs active; NBA points Unders active; NBA rebounds Overs active; NBA rebounds Unders active; NBA assists Overs active; NBA assists Unders active; NBA threes Overs active; NBA threes Unders active; NBA pts+reb+ast Overs active; NBA pts+reb+ast Unders active

## CFB
Updated 3.7 hours ago, odds from odds_api, credits left 287.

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
| calibration / pass_yds | 456 | 50.0% | 47.6% | -2.4 | -1.02 |
| calibration / pass_td | 456 | 49.0% | 48.2% | -0.8 | -0.34 |
| calibration / td | 2022 | 36.5% | 36.9% | +0.4 | 0.37 |
| calibration / rush_yds | 694 | 49.4% | 47.6% | -1.8 | -0.95 |
| calibration / rec | 1162 | 49.1% | 55.2% | +6.1 | 4.16 |
| calibration / rec_yds | 811 | 49.6% | 55.0% | +5.4 | 3.08 |
| alt (tickets) | 85 | 46.2% | 44.7% | -1.5 | -0.28 |
| teasers (legs) | 1076 | 65.7% | 66.7% | +1.0 | 0.69 |

Parlay tickets in units (1 unit a ticket). Bet-at = the shortest price the page says to take, so it is the best case for following the page. Hard Rock's own same-game price isn't in the odds feed.

| Tickets | W-L | At bet-at price | At fair price | At Hard Rock's price |
|---|---|---|---|---|
| alt | 38-47 | -3.97u (-10.7%) over 37 | -2.26u (-2.7%) over 85 | n/a |

Gates: CFB spreads paused; CFB totals paused; CFB moneyline paused

## Soccer
Updated 4.4 hours ago, odds from odds_api, credits left 50.

| Record | W-L | Hit | Units | Return | z |
|---|---|---|---|---|---|
| picks / 1x2 | 87-242 | 26.4% | -30.55 | -9.3% | -1.77 |
| picks / total | 163-166 | 49.5% | -28.47 | -8.7% | -1.65 |
| picks / btts | 183-146 | 55.6% | None | None% | None |
| picks / ah | 161-149 | 51.9% | -6.67 | -2.2% | -0.4 |
| picks / dnb | 160-78 | 67.2% | 0.0 | 0.0% | 0.0 |
| picks_by_league / champ / 1x2 | 40-105 | 27.6% | -22.78 | -15.7% | -1.99 |
| picks_by_league / champ / total | 64-81 | 44.1% | -24.12 | -16.6% | -2.11 |
| picks_by_league / champ / btts | 86-59 | 59.3% | None | None% | None |
| picks_by_league / champ / ah | 70-65 | 51.9% | 0.88 | 0.7% | 0.08 |
| picks_by_league / champ / dnb | 67-35 | 65.7% | 0.0 | 0.0% | 0.0 |
| picks_by_league / epl / 1x2 | 24-76 | 24.0% | -11.82 | -11.8% | -1.24 |
| picks_by_league / epl / total | 53-47 | 53.0% | -1.55 | -1.6% | -0.16 |
| picks_by_league / epl / btts | 52-48 | 52.0% | None | None% | None |
| picks_by_league / epl / ah | 51-45 | 53.1% | -2.7 | -2.8% | -0.29 |
| picks_by_league / laliga / 1x2 | 23-61 | 27.4% | 4.04 | 4.8% | 0.46 |
| picks_by_league / laliga / total | 46-38 | 54.8% | -2.8 | -3.3% | -0.32 |
| picks_by_league / laliga / btts | 45-39 | 53.6% | None | None% | None |
| picks_by_league / laliga / ah | 40-39 | 50.6% | -4.85 | -6.1% | -0.57 |
| picks_by_league / epl / dnb | 45-25 | 64.3% | 0.0 | 0.0% | 0.0 |
| picks_by_league / laliga / dnb | 48-18 | 72.7% | 0.0 | 0.0% | 0.0 |
| plays | 10-14 | 41.7% | 6.95 | 29.0% | 1.5 |
| rule | 7-13 | 35.0% | 5.03 | 25.2% | 1.19 |
| by_type / 1x2 | 6-13 | 31.6% | 4.15 | 21.8% | 1.0 |
| by_league / champ | 7-7 | 50.0% | 2.95 | 21.1% | 0.83 |
| by_league / laliga | 2-6 | 25.0% | 1.0 | 12.5% | 0.37 |
| by_type / ah | 4-1 | 80.0% | 2.8 | 56.1% | 1.32 |

| Said vs hit | n | Said | Hit | Gap | z |
|---|---|---|---|---|---|
| calibration / goal | 7762 | 10.0% | 9.4% | -0.6 | -1.76 |
| calibration / sot1 | 7762 | 26.7% | 25.9% | -0.8 | -1.59 |
| calibration / sot2 | 7762 | 5.9% | 6.4% | +0.5 | 1.87 |
| alt_parlays (tickets) | 192 | 47.8% | 50.5% | +2.7 | 0.75 |
| alt_parlays (legs) | 576 | 74.5% | 75.7% | +1.2 | 0.66 |
| cross_parlays (tickets) | 43 | 50.6% | 53.5% | +2.9 | 0.38 |
| cross_parlays (legs) | 129 | 79.7% | 84.5% | +4.8 | 1.36 |
| cross_parlays / by_style / spreads (tickets) | 20 | 51.1% | 45.0% | -6.1 | -0.55 |
| cross_parlays / by_style / mix (tickets) | 23 | 50.2% | 60.9% | +10.7 | 1.03 |

Parlay tickets in units (1 unit a ticket). Bet-at = the shortest price the page says to take, so it is the best case for following the page. Hard Rock's own same-game price isn't in the odds feed.

| Tickets | W-L | At bet-at price | At fair price | At Hard Rock's price |
|---|---|---|---|---|
| alt_parlays | 97-95 | +22.11u (+12.9%) over 172 | +10.36u (+5.4%) over 192 | n/a |
| cross_parlays | 23-20 | +3.53u (+8.2%) over 43 | +2.15u (+5.0%) over 43 | -2.0u (-100.0%) over 2 |

Gates: Soccer match result paused; Soccer Asian handicap paused; Soccer totals paused
