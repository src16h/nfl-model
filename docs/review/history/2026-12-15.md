# Weekly model review, 2026-12-15

Flags first (high, then medium, then info). Every number is a graded record from the site's own data.

| Level | Sport | What | Why |
|---|---|---|---|
| high | CFB | losing: picks / total | 49-67, -22.69u, -19.6% (z -2.22) |
| high | CFB | said vs hit: calibration / rec | said 49.1%, hit 55.3% over 1113 (z 4.14) |
| high | CFB | said vs hit: calibration / rec_yds | said 49.6%, hit 54.9% over 780 (z 2.96) |
| high | NBA | said vs hit: calibration / reb | said 49.7%, hit 54.7% over 6121 (z 7.82) |
| high | NFL | said vs hit: alt_leg_types / QB pass attempts Over | said 75.6%, hit 51.4% over 37 (z -3.43) |
| high | NFL | said vs hit: alt_leg_types / QB completions Over | said 77.5%, hit 50.8% over 65 (z -5.15) |
| high | NFL | said vs hit: alt_leg_types / QB pass attempts Under | said 77.0%, hit 64.2% over 67 (z -2.49) |
| high | NFL | said vs hit: alt_leg_types / QB completions Under | said 79.1%, hit 68.5% over 92 (z -2.5) |
| high | NHL | losing: picks / ml | 207-269, -67.12u, -14.1% (z -3.24) |
| high | NHL | losing: picks / pl | 244-232, -44.41u, -9.3% (z -2.14) |
| high | NHL | losing: picks / total | 217-259, -56.16u, -11.8% (z -2.71) |
| high | NHL | said vs hit: calibration / saves | said 50.0%, hit 33.6% over 898 (z -9.83) |
| high | Soccer | losing: picks_by_league / champ / total | 53-68, -21.33u, -17.6% (z -2.04) |
| medium | CFB | losing: picks / spread | 50-65, -19.61u, -17.1% (z -1.92) |
| medium | CFB | losing: picks / ml | 53-57, -10.01u, -9.1% (z -1.0) |
| medium | CFB | losing: early_totals | 17-18, -2.88u, -8.2% (z -0.51) |
| medium | CFB | losing: plays | 19-22, -4.98u, -12.1% (z -0.82) |
| medium | CFB | parlays losing even at the bet-at price: alt | 14-23, -3.97u (-10.7%) at the shortest price the page says to take |
| medium | NBA | losing: picks / total | 136-153, -30.09u, -10.4% (z -1.86) |
| medium | NBA | said vs hit: alt (tickets) | said 48.2%, hit 59.3% over 27 (z 1.15) |
| medium | NBA | said vs hit: cross_parlays / by_style / spreads (tickets) | said 44.9%, hit 56.7% over 30 (z 1.3) |
| medium | NBA | said vs hit: cross_parlays / by_style / mix (tickets) | said 44.7%, hit 36.7% over 30 (z -0.88) |
| medium | NBA | diagnosed: pts Unders | plays 9-11 (-15.4%); top cause: Projection bias: results ran 1.74 above the model's middle number on 2261 pts props, while the book's line missed by only +0.24. The model's |
| medium | NFL | said vs hit: tds / Anytime TD / bins / 5 | said 69.7%, hit 80.0% over 30 (z 1.23) |
| medium | NFL | diagnosed: pass_yds Overs | plays 3-3 (-5.2%); top cause: Overconfidence: the model gave the bet side 67.1% and it hit 54.5% over 112. Shrink this prop type's chance toward the book's (betrules real |
| medium | NFL | diagnosed: pass_yds Unders | plays 3-2 (13.9%); top cause: Overconfidence: the model gave the bet side 61.2% and it hit 40.6% over 96. Shrink this prop type's chance toward the book's (betrules reali |
| medium | NFL | diagnosed: rec Overs | plays 8-17 (-34.7%); top cause: Overconfidence: the model gave the bet side 52.3% and it hit 32.0% over 25. Shrink this prop type's chance toward the book's (betrules reali |
| medium | NFL | diagnosed: rec Unders | plays 10-11 (-13.7%); top cause: Role / volume: lines over 2.5 did much worse (30.0% vs 63.6%). High lines are stars the market prices sharply; the model adds little there. |
| medium | NFL | diagnosed: rec_yds Overs | plays 21-18 (2.0%); top cause: No flaw found, and the plays are at break-even or better. If this type is paused, the gate's shadow record decides when it comes back (40+ g |
| medium | NFL | diagnosed: rush_yds Overs | plays 2-4 (-37.5%); top cause: Overconfidence: the model gave the bet side 70.7% and it hit 43.4% over 318. Shrink this prop type's chance toward the book's (betrules real |
| medium | NHL | said vs hit: alt_hr (tickets) | said 66.0%, hit 56.5% over 23 (z -0.96) |
| medium | NHL | diagnosed: points Overs | plays 5-17 (-32.7%); top cause: No single cause stands out: the losses look like the model having no edge on this prop type rather than one fixable flaw. Keep it paused (sh |
| medium | NHL | diagnosed: points Unders | plays 106-104 (-4.8%); top cause: Overconfidence: the model gave the bet side 55.7% and it hit 34.2% over 38. Shrink this prop type's chance toward the book's (betrules reali |
| medium | Soccer | losing: picks / total | 134-139, -25.36u, -9.3% (z -1.62) |
| medium | Soccer | losing: picks_by_league / epl / 1x2 | 19-60, -7.48u, -9.5% (z -0.89) |
| medium | Soccer | losing: picks_by_league / champ / 1x2 | 33-88, -20.08u, -16.6% (z -1.92) |
| info | NFL | winning: live_record / picks / total | 90-69, +12.82u, +8.1% (z 1.07) |
| info | Soccer | winning: picks_by_league / laliga / 1x2 | 20-53, +10.3u, +14.1% (z 1.27) |

## Drawdowns and baselines

Every bet record in betting order (worst drop from a high point, longest losing run), and the model next to a dumb baseline on the same games. A record only counts as an edge if it beats the baseline.

| Sport | Record | Bets | Units | Return | Max drawdown | Longest losing run |
|---|---|---|---|---|---|---|
| NFL | game plays | 9 | -4.14 | -46.0% | -4.14u | 3 |
| NFL | prop plays | 161 | -0.03 | -0.0% | -21.51u | 7 |
| NHL | game plays (recent list only) | 60 | +7.02 | 11.7% | -8.0u | 8 |
| NHL | prop plays | 463 | -13.62 | -2.9% | -36.07u | 6 |
| NBA | game plays | 8 | -8.0 | -100.0% | -8.0u | 8 |
| NBA | prop plays | 76 | +0.67 | 0.9% | -10.89u | 6 |
| CFB | game plays | 41 | -4.98 | -12.1% | -7.14u | 6 |
| CFB | prop plays | 240 | +13.54 | 5.6% | -15.93u | 6 |
| Soccer | game plays | 24 | +6.95 | 29.0% | -4.0u | 4 |

| Sport | What | Model | Baseline |
|---|---|---|---|
| NFL | moneyline leans | 142 bets, +7.74u (5.5%) | always the favorite: 142 bets, -1.78u (-1.3%) |
| NFL | prop plays | 161 bets, -0.03u (-0.0%) | every lean of the same types: 3008 bets, -129.88u (-4.3%) |
| NHL | moneyline leans | 461 bets, -67.12u (-14.6%) | always the favorite: 461 bets, +17.35u (3.8%) |
| NHL | moneyline plays | 23 bets, +4.47u (19.4%) | always the favorite: 23 bets, -3.02u (-13.1%) |
| NHL | prop plays | 463 bets, -13.62u (-2.9%) | every lean of the same types: 7378 bets, -253.05u (-3.4%) |
| NBA | moneyline leans | 288 bets, -18.16u (-6.3%) | always the favorite: 288 bets, -17.82u (-6.2%) |
| NBA | moneyline plays | 3 bets, -3.0u (-100.0%) | always the favorite: 3 bets, +0.38u (12.8%) |
| NBA | prop plays | 76 bets, +0.67u (0.9%) | every lean of the same types: 3077 bets, -94.58u (-3.1%) |
| CFB | moneyline leans | 242 bets, -18.75u (-7.7%) | always the favorite: 242 bets, -20.38u (-8.4%) |
| CFB | moneyline plays | 2 bets, -2.0u (-100.0%) | always the favorite: 2 bets, +0.13u (6.7%) |
| CFB | prop plays | 240 bets, +13.54u (5.6%) | every lean of the same types: 2060 bets, -108.54u (-5.3%) |
| Soccer | moneyline leans | 265 bets, -17.25u (-6.5%) | always the favorite: 265 bets, -23.26u (-8.8%) |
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
| weekly.yml | 15 | 0 min | 0 min | 0 | 0 |


## Prop diagnoses
Every prop type that is losing (20+ plays, -8% or worse) or paused, with what's driving it.

### NFL pass_yds Overs
Plays 3-3 (-0.31u, -5.2%); every Over lean 61-51 (2.6%). Checks use every lean on this side (too few plays).

**Likely causes, most likely first:**
1. Overconfidence: the model gave the bet side 67.1% and it hit 54.5% over 112. Shrink this prop type's chance toward the book's (betrules realization k) or raise its edge bar.

<details><summary>All checks</summary>

```
{
 "projection": {
  "n": 208,
  "actual_minus_model": -2.6,
  "actual_minus_line": 4.85,
  "over_rate_at_fair": 51.0,
  "over_rate_z": 0.28
 },
 "calibration_p_raw": {
  "n": 112,
  "said": 67.1,
  "hit": 54.5
 },
 "book_said": {
  "n": 112,
  "book": 50.0,
  "hit": 54.5
 },
 "by_edge": [
  {
   "edge": "4-8",
   "n": 25,
   "w": 14,
   "l": 11,
   "pct": 56.0,
   "units": 1.33,
   "roi": 5.3
  },
  {
   "edge": "8-+",
   "n": 87,
   "w": 47,
   "l": 40,
   "pct": 54.0,
   "units": 1.58,
   "roi": 1.8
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
   "n": 112,
   "w": 61,
   "l": 51,
   "pct": 54.5,
   "units": 2.91,
   "roi": 2.6
  }
 },
 "price": {
  "avg_breakeven": 53.1,
  "hit": 54.5,
  "heavy_juice_share": 0.0
 },
 "line_size": {
  "<= 205.5": {
   "n": 59,
   "w": 33,
   "l": 26,
   "pct": 55.9,
   "units": 3.07,
   "roi": 5.2
  },
  "> 205.5": {
   "n": 53,
   "w": 28,
   "l": 25,
   "pct": 52.8,
   "units": -0.16,
   "roi": -0.3
  }
 },
 "zeros": {
  "n": 2,
  "of": 112,
  "share": 1.8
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
   "date": "w06",
   "n": 12,
   "w": 7,
   "l": 5,
   "pct": 58.3,
   "units": 1.27,
   "roi": 10.6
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
   "n": 55,
   "w": 29,
   "l": 26,
   "pct": 52.7,
   "units": -0.7,
   "roi": -1.3
  }
 }
}
```
</details>

### NFL pass_yds Unders
Plays 3-2 (+0.69u, 13.9%); every Under lean 39-57 (-23.5%). Checks use every lean on this side (too few plays).

**Likely causes, most likely first:**
1. Overconfidence: the model gave the bet side 61.2% and it hit 40.6% over 96. Shrink this prop type's chance toward the book's (betrules realization k) or raise its edge bar.
2. Bigger edges did worse (32.3% at 8+ points vs 58% below): big gaps from the book usually mean news the model can't see (injury, role, lineup). Cap the edge for pass_yds lower.

<details><summary>All checks</summary>

```
{
 "projection": {
  "n": 208,
  "actual_minus_model": -2.6,
  "actual_minus_line": 4.85,
  "over_rate_at_fair": 51.0,
  "over_rate_z": 0.28
 },
 "calibration_p_raw": {
  "n": 96,
  "said": 61.2,
  "hit": 40.6
 },
 "book_said": {
  "n": 96,
  "book": 50.0,
  "hit": 40.6
 },
 "by_edge": [
  {
   "edge": "4-8",
   "n": 31,
   "w": 18,
   "l": 13,
   "pct": 58.1,
   "units": 2.9,
   "roi": 9.4
  },
  {
   "edge": "8-+",
   "n": 65,
   "w": 21,
   "l": 44,
   "pct": 32.3,
   "units": -25.42,
   "roi": -39.1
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
   "n": 96,
   "w": 39,
   "l": 57,
   "pct": 40.6,
   "units": -22.52,
   "roi": -23.5
  }
 },
 "price": {
  "avg_breakeven": 53.1,
  "hit": 40.6,
  "heavy_juice_share": 0.0
 },
 "line_size": {
  "<= 244.5": {
   "n": 50,
   "w": 21,
   "l": 29,
   "pct": 42.0,
   "units": -10.41,
   "roi": -20.8
  },
  "> 244.5": {
   "n": 46,
   "w": 18,
   "l": 28,
   "pct": 39.1,
   "units": -12.11,
   "roi": -26.3
  }
 },
 "clustering": [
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
  },
  {
   "date": "w14",
   "n": 11,
   "w": 5,
   "l": 6,
   "pct": 45.5,
   "units": -1.65,
   "roi": -15.0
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
   "n": 51,
   "w": 19,
   "l": 32,
   "pct": 37.3,
   "units": -15.39,
   "roi": -30.2
  }
 }
}
```
</details>

### NFL rec Overs
Plays 8-17 (-8.68u, -34.7%); every Over lean 239-258 (-4.5%). Checks use plays.

**Likely causes, most likely first:**
1. Overconfidence: the model gave the bet side 52.3% and it hit 32.0% over 25. Shrink this prop type's chance toward the book's (betrules realization k) or raise its edge bar.

<details><summary>All checks</summary>

```
{
 "projection": {
  "n": 1101,
  "actual_minus_model": 0.36,
  "actual_minus_line": 0.07,
  "over_rate_at_fair": 56.2,
  "over_rate_z": 3.68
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
   "n": 497,
   "w": 239,
   "l": 258,
   "pct": 48.1,
   "units": -22.14,
   "roi": -4.5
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
Plays 10-11 (-2.87u, -13.7%); every Under lean 322-282 (-0.4%). Checks use plays.

**Likely causes, most likely first:**
1. Role / volume: lines over 2.5 did much worse (30.0% vs 63.6%). High lines are stars the market prices sharply; the model adds little there.
2. Projection bias: results ran 0.36 above the model's middle number on 1101 rec props, while the book's line missed by only +0.07. The model's level for rec is off; shift it up (or let the prop bias correction learn faster).

<details><summary>All checks</summary>

```
{
 "projection": {
  "n": 1101,
  "actual_minus_model": 0.36,
  "actual_minus_line": 0.07,
  "over_rate_at_fair": 56.2,
  "over_rate_z": 3.68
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
   "n": 604,
   "w": 322,
   "l": 282,
   "pct": 53.3,
   "units": -2.47,
   "roi": -0.4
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
Plays 21-18 (+0.78u, 2.0%); every Over lean 251-255 (-6.6%). Checks use plays.

**Likely causes, most likely first:**
1. No flaw found, and the plays are at break-even or better. If this type is paused, the gate's shadow record decides when it comes back (40+ graded over 3+ weeks, positive return, closing value not negative).

<details><summary>All checks</summary>

```
{
 "projection": {
  "n": 1108,
  "actual_minus_model": 6.75,
  "actual_minus_line": 4.51,
  "over_rate_at_fair": 52.2,
  "over_rate_z": 1.44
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
   "n": 506,
   "w": 251,
   "l": 255,
   "pct": 49.6,
   "units": -33.27,
   "roi": -6.6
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
Plays 2-4 (-2.25u, -37.5%); every Over lean 138-180 (-18.0%). Checks use every lean on this side (too few plays).

**Likely causes, most likely first:**
1. Overconfidence: the model gave the bet side 70.7% and it hit 43.4% over 318. Shrink this prop type's chance toward the book's (betrules realization k) or raise its edge bar.

<details><summary>All checks</summary>

```
{
 "projection": {
  "n": 591,
  "actual_minus_model": 1.58,
  "actual_minus_line": 3.35,
  "over_rate_at_fair": 42.7,
  "over_rate_z": -3.54
 },
 "calibration_p_raw": {
  "n": 318,
  "said": 70.7,
  "hit": 43.4
 },
 "book_said": {
  "n": 318,
  "book": 49.8,
  "hit": 43.4
 },
 "by_edge": [
  {
   "edge": "4-8",
   "n": 53,
   "w": 17,
   "l": 36,
   "pct": 32.1,
   "units": -20.86,
   "roi": -39.4
  },
  {
   "edge": "8-+",
   "n": 265,
   "w": 121,
   "l": 144,
   "pct": 45.7,
   "units": -36.23,
   "roi": -13.7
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
   "n": 318,
   "w": 138,
   "l": 180,
   "pct": 43.4,
   "units": -57.09,
   "roi": -18.0
  }
 },
 "price": {
  "avg_breakeven": 52.9,
  "hit": 43.4,
  "heavy_juice_share": 0.0
 },
 "line_size": {
  "<= 17.5": {
   "n": 161,
   "w": 71,
   "l": 90,
   "pct": 44.1,
   "units": -26.69,
   "roi": -16.6
  },
  "> 17.5": {
   "n": 157,
   "w": 67,
   "l": 90,
   "pct": 42.7,
   "units": -30.41,
   "roi": -19.4
  }
 },
 "zeros": {
  "n": 28,
  "of": 293,
  "share": 9.6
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
   "n": 142,
   "w": 61,
   "l": 81,
   "pct": 43.0,
   "units": -26.9,
   "roi": -18.9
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
Plays 9-11 (-3.08u, -15.4%); every Under lean 857-768 (-1.4%). Checks use plays.

**Likely causes, most likely first:**
1. Projection bias: results ran 1.74 above the model's middle number on 2261 pts props, while the book's line missed by only +0.24. The model's level for pts is off; shift it up (or let the prop bias correction learn faster).

<details><summary>All checks</summary>

```
{
 "projection": {
  "n": 2261,
  "actual_minus_model": 1.74,
  "actual_minus_line": 0.24,
  "over_rate_at_fair": 56.4,
  "over_rate_z": 6.08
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
   "n": 1625,
   "w": 857,
   "l": 768,
   "pct": 52.7,
   "units": -22.02,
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
Updated 12.8 hours ago, odds from odds_api, credits left 202.

| Record | W-L | Hit | Units | Return | z |
|---|---|---|---|---|---|
| plays_record / props | 85-76 | 52.8% | -0.03 | -0.0% | -0.0 |
| live_record / picks / total | 90-69 | 56.6% | 12.82 | 8.1% | 1.07 |
| live_record / picks / moneyline | 100-58 | 63.3% | 7.74 | 4.9% | 0.65 |
| live_record / picks / spread | 81-70 | 53.6% | 3.64 | 2.4% | 0.31 |
| alt_plays | 10-27 | 27.0% | 8.96 | 24.2% | 1.55 |
| alt_plays / by_market / spread | 7-25 | 21.9% | 6.03 | 18.9% | 1.13 |
| live_record / picks_by_week / 4 / total | 6-10 | 37.5% | -4.55 | -28.4% | -1.2 |
| live_record / picks_by_week / 4 / moneyline | 9-7 | 56.2% | None | None% | None |
| live_record / picks_by_week / 12 / total | 10-6 | 62.5% | 3.09 | 19.3% | 0.81 |
| live_record / picks_by_week / 12 / moneyline | 9-7 | 56.2% | -1.91 | -11.9% | -0.5 |
| live_record / picks_by_week / 5 / total | 8-7 | 53.3% | 0.27 | 1.8% | 0.07 |
| live_record / picks_by_week / 9 / total | 5-10 | 33.3% | -5.45 | -36.3% | -1.48 |
| live_record / picks_by_week / 9 / moneyline | 12-3 | 80.0% | 2.22 | 14.8% | 0.6 |
| live_record / picks_by_week / 12 / spread | 6-9 | 40.0% | -3.55 | -23.7% | -0.96 |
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
| live_record / picks_by_week / 14 / total | 9-5 | 64.3% | 3.18 | 22.7% | 0.89 |
| live_record / picks_by_week / 14 / moneyline | 7-7 | 50.0% | -1.75 | -12.5% | -0.49 |
| live_record / picks_by_week / 11 / spread | 8-5 | 61.5% | 2.27 | 17.5% | 0.66 |
| live_record / picks_by_week / 11 / total | 8-5 | 61.5% | 2.27 | 17.5% | 0.66 |
| live_record / picks_by_week / 11 / moneyline | 10-3 | 76.9% | 2.19 | 16.8% | 0.64 |
| live_record / picks_by_week / 14 / spread | 6-7 | 46.2% | -1.55 | -11.9% | -0.45 |
| live_record / picks_by_week / 7 / spread | 8-4 | 66.7% | 3.27 | 27.2% | 0.99 |
| alt_plays / by_market / team_total | 3-2 | 60.0% | 2.92 | 58.4% | 1.37 |

| Said vs hit | n | Said | Hit | Gap | z |
|---|---|---|---|---|---|
| tds / Anytime TD | 2379 | 23.6% | 24.5% | +0.9 | 1.03 |
| tds / Anytime TD / bins / 0 | 337 | 6.1% | 10.4% | +4.3 | 3.3 |
| tds / Anytime TD / bins / 1 | 784 | 15.1% | 14.7% | -0.4 | -0.31 |
| tds / Anytime TD / bins / 2 | 816 | 26.4% | 27.7% | +1.3 | 0.84 |
| tds / Anytime TD / bins / 3 | 313 | 41.2% | 39.6% | -1.6 | -0.58 |
| tds / Anytime TD / bins / 4 | 99 | 56.4% | 58.6% | +2.2 | 0.44 |
| tds / Anytime TD / bins / 5 | 30 | 69.7% | 80.0% | +10.3 | 1.23 |
| tds / 2+ TDs | 2141 | 4.6% | 4.1% | -0.5 | -1.1 |
| tds / 2+ TDs / bins / 0 | 1872 | 2.8% | 2.4% | -0.4 | -1.05 |
| tds / 2+ TDs / bins / 1 | 196 | 13.5% | 13.3% | -0.2 | -0.08 |
| tds / 2+ TDs / bins / 2 | 64 | 26.1% | 25.0% | -1.1 | -0.2 |
| tds / 2+ TDs / bins / 3 | 9 | 40.1% | 22.2% | -17.9 | -1.1 |
| combos / QB + WR1 overs | 271 | 31.5% | 34.7% | +3.2 | 1.13 |
| combos / QB over + opponent team total over | 276 | 25.3% | 27.9% | +2.6 | 0.99 |
| combos / QB over + team covers | 264 | 27.7% | 28.8% | +1.1 | 0.4 |
| combos / QB over + team total over | 276 | 29.6% | 31.9% | +2.3 | 0.84 |
| combos / RB1 anytime TD + team wins | 277 | 28.9% | 30.0% | +1.1 | 0.4 |
| combos / RB1 rush over + team wins | 277 | 26.8% | 23.1% | -3.7 | -1.39 |
| combos / WR1 over + team total over | 281 | 26.2% | 25.3% | -0.9 | -0.34 |
| combos / team total over + game over | 286 | 37.4% | 40.6% | +3.2 | 1.12 |
| combo_total | 2208 | 29.2% | 30.3% | +1.1 | 1.14 |
| alt_parlays (tickets) | 97 | 49.5% | 43.3% | -6.2 | -1.22 |
| alt_parlays (legs) | 354 | 82.0% | 78.0% | -4.0 | -1.96 |
| alt_parlays / by_v / 1 (tickets) | 39 | 46.3% | 38.5% | -7.8 | -0.98 |
| alt_parlays / by_v / 2 (tickets) | 58 | 51.6% | 46.6% | -5.0 | -0.76 |
| alt_mix (tickets) | 44 | 50.3% | 47.7% | -2.6 | -0.34 |
| alt_mix / by_v / 1 (tickets) | 9 | 47.1% | 44.4% | -2.7 | -0.16 |
| alt_mix / by_v / 2 (tickets) | 35 | 51.2% | 48.6% | -2.6 | -0.31 |
| alt_ladder (tickets) | 6 | 58.4% | 66.7% | +8.3 | 0.41 |
| alt_leg_types / QB pass attempts Over | 37 | 75.6% | 51.4% | -24.2 | -3.43 |
| alt_leg_types / QB completions Over | 65 | 77.5% | 50.8% | -26.7 | -5.15 |
| alt_leg_types / QB passing yards Over | 129 | 74.2% | 75.2% | +1.0 | 0.26 |
| alt_leg_types / RB rushing yards Over | 122 | 76.3% | 74.6% | -1.7 | -0.44 |
| alt_leg_types / TE receiving yards Over | 70 | 75.9% | 71.4% | -4.5 | -0.88 |
| alt_leg_types / QB pass attempts Under | 67 | 77.0% | 64.2% | -12.8 | -2.49 |
| alt_leg_types / QB completions Under | 92 | 79.1% | 68.5% | -10.6 | -2.5 |
| alt_leg_types / Receptions Under (any position) | 439 | 83.4% | 80.9% | -2.5 | -1.41 |
| alt_leg_types / WR receiving yards Over | 244 | 75.1% | 75.0% | -0.1 | -0.04 |
| alt_leg_types / Receptions Over (any position) | 146 | 76.3% | 82.9% | +6.6 | 1.88 |
| teasers (legs) | 632 | 68.5% | 69.3% | +0.8 | 0.43 |
| weather / overs (tickets) | 187 | 48.3% | 42.2% | -6.1 | -1.67 |
| cross_parlays (tickets) | 10 | 44.9% | 40.0% | -4.9 | -0.31 |
| cross_parlays (legs) | 30 | 76.6% | 76.7% | +0.1 | 0.01 |
| cross_parlays / by_style / spreads (tickets) | 5 | 44.8% | 40.0% | -4.8 | -0.22 |
| cross_parlays / by_style / mix (tickets) | 5 | 44.9% | 40.0% | -4.9 | -0.22 |

Parlay tickets in units (1 unit a ticket). Bet-at = the shortest price the page says to take, so it is the best case for following the page. Hard Rock's own same-game price isn't in the odds feed.

| Tickets | W-L | At bet-at price | At fair price | At Hard Rock's price |
|---|---|---|---|---|
| alt_parlays | 42-55 | -1.22u (-2.1%) over 58 | -11.21u (-11.6%) over 97 | n/a |
| alt_mix | 21-23 | +1.71u (+4.9%) over 35 | -1.22u (-2.8%) over 44 | n/a |
| alt_ladder | 4-2 | +1.13u (+18.9%) over 6 | +0.67u (+11.1%) over 6 | n/a |
| cross_parlays | 4-6 | -0.8u (-8.0%) over 10 | -1.06u (-10.6%) over 10 | n/a |

Gates: NFL prop Overs (yardage) paused; NFL receptions props paused; NFL passing-yard Unders paused; NFL longest completion Unders paused; NFL longest completion Overs paused; NFL spreads paused; NFL totals paused

## NHL
Updated 9.7 hours ago, odds from odds_api, credits left 219.

Prop plays with a closing price since 2026-11-12: 16 of 18, 15 at the same line (the only ones with a closing value) (closing pulls owed to alt lines: 2).

| Record | W-L | Hit | Units | Return | z |
|---|---|---|---|---|---|
| picks / ml | 207-269 | 43.5% | -67.12 | -14.1% | -3.24 |
| picks / pl | 244-232 | 51.3% | -44.41 | -9.3% | -2.14 |
| picks / total | 217-259 | 45.6% | -56.16 | -11.8% | -2.71 |
| prop_plays | 234-229 | 50.5% | -13.62 | -2.9% | -0.66 |
| by_type / prop / points|Under | 106-104 | 50.5% | -10.14 | -4.8% | -0.73 |
| by_type / prop / sog|Under | 101-94 | 51.8% | -1.06 | -0.5% | -0.07 |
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
| calibration / sog | 16121 | 50.0% | 48.9% | -1.1 | -2.79 |
| calibration / goals | 16121 | 15.8% | 15.7% | -0.1 | -0.35 |
| calibration / assists | 16121 | 23.1% | 25.0% | +1.9 | 5.72 |
| calibration / points | 16121 | 33.5% | 35.7% | +2.2 | 5.92 |
| calibration / saves | 898 | 50.0% | 33.6% | -16.4 | -9.83 |
| alt (tickets) | 291 | 50.0% | 50.5% | +0.5 | 0.17 |
| alt_mix (tickets) | 284 | 49.6% | 49.3% | -0.3 | -0.1 |
| alt_ladder (tickets) | 112 | 57.9% | 62.5% | +4.6 | 0.99 |
| alt_hr (tickets) | 23 | 66.0% | 56.5% | -9.5 | -0.96 |
| alt_old (tickets) | 48 | 46.2% | 39.6% | -6.6 | -0.92 |
| cross_parlays (tickets) | 69 | 47.6% | 52.2% | +4.6 | 0.77 |
| cross_parlays (legs) | 207 | 78.1% | 80.7% | +2.6 | 0.9 |
| cross_parlays / by_style / spreads (tickets) | 34 | 47.5% | 50.0% | +2.5 | 0.29 |
| cross_parlays / by_style / mix (tickets) | 35 | 47.8% | 54.3% | +6.5 | 0.77 |

Parlay tickets in units (1 unit a ticket). Bet-at = the shortest price the page says to take, so it is the best case for following the page. Hard Rock's own same-game price isn't in the odds feed.

| Tickets | W-L | At bet-at price | At fair price | At Hard Rock's price |
|---|---|---|---|---|
| alt | 147-144 | +14.67u (+6.0%) over 243 | +4.04u (+1.4%) over 291 | n/a |
| alt_mix | 140-144 | +15.98u (+6.3%) over 254 | -1.08u (-0.4%) over 284 | n/a |
| alt_ladder | 70-42 | +17.5u (+15.6%) over 112 | +9.06u (+8.1%) over 112 | n/a |
| alt_hr | 13-10 | n/a | -3.1u (-13.5%) over 23 | n/a |
| alt_old | 19-29 | n/a | -6.7u (-14.0%) over 48 | n/a |
| cross_parlays | 36-33 | +9.36u (+13.6%) over 69 | +7.05u (+10.2%) over 69 | n/a |

Gates: NHL points props (Unders) paused; NHL edge parlays paused; NHL moneyline paused; NHL puck line paused; NHL totals paused; NHL shots on goal Overs active; NHL shots on goal Unders active; NHL goals Overs active; NHL assists Overs active; NHL assists Unders active

## NBA
Updated 10.3 hours ago, odds from odds_api, credits left 226.

Prop plays with a closing price since 2026-11-12: 1 of 1, 0 at the same line (the only ones with a closing value).

| Record | W-L | Hit | Units | Return | z |
|---|---|---|---|---|---|
| picks / ml | 132-157 | 45.7% | -18.16 | -6.3% | -1.12 |
| picks / spread | 147-142 | 50.9% | -9.42 | -3.3% | -0.58 |
| picks / total | 136-153 | 47.1% | -30.09 | -10.4% | -1.86 |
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
| calibration / pts | 6121 | 50.0% | 50.7% | +0.7 | 1.1 |
| calibration / reb | 6121 | 49.7% | 54.7% | +5.0 | 7.82 |
| calibration / ast | 6121 | 49.2% | 53.1% | +3.9 | 6.1 |
| calibration / fg3m | 6121 | 42.8% | 45.8% | +3.0 | 4.74 |
| calibration / pra | 6121 | 50.0% | 53.5% | +3.5 | 5.48 |
| alt (tickets) | 27 | 48.2% | 59.3% | +11.1 | 1.15 |
| alt_mix (tickets) | 138 | 53.8% | 60.1% | +6.3 | 1.48 |
| cross_parlays (tickets) | 60 | 44.8% | 46.7% | +1.9 | 0.3 |
| cross_parlays (legs) | 180 | 76.6% | 77.2% | +0.6 | 0.19 |
| cross_parlays / by_style / spreads (tickets) | 30 | 44.9% | 56.7% | +11.8 | 1.3 |
| cross_parlays / by_style / mix (tickets) | 30 | 44.7% | 36.7% | -8.0 | -0.88 |

Parlay tickets in units (1 unit a ticket). Bet-at = the shortest price the page says to take, so it is the best case for following the page. Hard Rock's own same-game price isn't in the odds feed.

| Tickets | W-L | At bet-at price | At fair price | At Hard Rock's price |
|---|---|---|---|---|
| alt | 16-11 | +8.53u (+31.6%) over 27 | +6.22u (+23.1%) over 27 | n/a |
| alt_mix | 83-55 | +27.77u (+20.1%) over 138 | +16.9u (+12.2%) over 138 | n/a |
| cross_parlays | 28-32 | +4.31u (+7.2%) over 60 | +2.43u (+4.1%) over 60 | n/a |

Gates: NBA edge parlays active; NBA moneyline paused; NBA spreads paused; NBA totals paused; NBA points Overs active; NBA points Unders active; NBA rebounds Overs active; NBA rebounds Unders active; NBA assists Overs active; NBA assists Unders active; NBA threes Overs active; NBA threes Unders active; NBA pts+reb+ast Overs active; NBA pts+reb+ast Unders active

## CFB
Updated 21.6 hours ago, odds from odds_api, credits left 431.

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
| calibration / pass_yds | 437 | 50.0% | 47.6% | -2.4 | -1.0 |
| calibration / pass_td | 437 | 48.9% | 48.1% | -0.8 | -0.33 |
| calibration / td | 1941 | 36.5% | 36.9% | +0.4 | 0.37 |
| calibration / rush_yds | 666 | 49.4% | 48.2% | -1.2 | -0.62 |
| calibration / rec | 1113 | 49.1% | 55.3% | +6.2 | 4.14 |
| calibration / rec_yds | 780 | 49.6% | 54.9% | +5.3 | 2.96 |
| alt (tickets) | 85 | 46.2% | 44.7% | -1.5 | -0.28 |
| teasers (legs) | 1024 | 65.7% | 67.0% | +1.3 | 0.88 |

Parlay tickets in units (1 unit a ticket). Bet-at = the shortest price the page says to take, so it is the best case for following the page. Hard Rock's own same-game price isn't in the odds feed.

| Tickets | W-L | At bet-at price | At fair price | At Hard Rock's price |
|---|---|---|---|---|
| alt | 38-47 | -3.97u (-10.7%) over 37 | -2.26u (-2.7%) over 85 | n/a |

Gates: CFB spreads paused; CFB totals paused; CFB moneyline paused

## Soccer
Updated 16.7 hours ago, odds from odds_api, credits left 254.

| Record | W-L | Hit | Units | Return | z |
|---|---|---|---|---|---|
| picks / 1x2 | 72-201 | 26.4% | -17.25 | -6.3% | -1.1 |
| picks / total | 134-139 | 49.1% | -25.36 | -9.3% | -1.62 |
| picks / btts | 149-124 | 54.6% | None | None% | None |
| picks / ah | 134-126 | 51.5% | -6.67 | -2.6% | -0.44 |
| picks / dnb | 133-65 | 67.2% | 0.0 | 0.0% | 0.0 |
| picks_by_league / champ / 1x2 | 33-88 | 27.3% | -20.08 | -16.6% | -1.92 |
| picks_by_league / champ / total | 53-68 | 43.8% | -21.33 | -17.6% | -2.04 |
| picks_by_league / champ / btts | 70-51 | 57.9% | None | None% | None |
| picks_by_league / champ / ah | 58-56 | 50.9% | 0.88 | 0.8% | 0.09 |
| picks_by_league / champ / dnb | 59-29 | 67.0% | 0.0 | 0.0% | 0.0 |
| picks_by_league / epl / 1x2 | 19-60 | 24.1% | -7.48 | -9.5% | -0.89 |
| picks_by_league / epl / total | 41-38 | 51.9% | -2.62 | -3.3% | -0.31 |
| picks_by_league / epl / btts | 39-40 | 49.4% | None | None% | None |
| picks_by_league / epl / ah | 40-36 | 52.6% | -2.7 | -3.6% | -0.33 |
| picks_by_league / laliga / 1x2 | 20-53 | 27.4% | 10.3 | 14.1% | 1.27 |
| picks_by_league / laliga / total | 40-33 | 54.8% | -1.41 | -1.9% | -0.17 |
| picks_by_league / laliga / btts | 40-33 | 54.8% | None | None% | None |
| picks_by_league / laliga / ah | 36-34 | 51.4% | -4.85 | -6.9% | -0.61 |
| picks_by_league / laliga / dnb | 39-17 | 69.6% | 0.0 | 0.0% | 0.0 |
| picks_by_league / epl / dnb | 35-19 | 64.8% | 0.0 | 0.0% | 0.0 |
| plays | 10-14 | 41.7% | 6.95 | 29.0% | 1.5 |
| rule | 7-13 | 35.0% | 5.03 | 25.2% | 1.19 |
| by_type / 1x2 | 6-13 | 31.6% | 4.15 | 21.8% | 1.0 |
| by_league / champ | 7-7 | 50.0% | 2.95 | 21.1% | 0.83 |
| by_league / laliga | 2-6 | 25.0% | 1.0 | 12.5% | 0.37 |
| by_type / ah | 4-1 | 80.0% | 2.8 | 56.1% | 1.32 |

| Said vs hit | n | Said | Hit | Gap | z |
|---|---|---|---|---|---|
| calibration / goal | 6449 | 10.0% | 9.5% | -0.5 | -1.34 |
| calibration / sot1 | 6449 | 26.6% | 25.7% | -0.9 | -1.64 |
| calibration / sot2 | 6449 | 5.9% | 6.2% | +0.3 | 1.02 |
| alt_parlays (tickets) | 160 | 47.8% | 51.9% | +4.1 | 1.04 |
| alt_parlays (legs) | 480 | 74.4% | 76.5% | +2.1 | 1.05 |
| cross_parlays (tickets) | 36 | 50.6% | 50.0% | -0.6 | -0.07 |
| cross_parlays (legs) | 108 | 79.8% | 83.3% | +3.5 | 0.91 |
| cross_parlays / by_style / spreads (tickets) | 17 | 51.2% | 47.1% | -4.1 | -0.34 |
| cross_parlays / by_style / mix (tickets) | 19 | 50.2% | 52.6% | +2.4 | 0.21 |

Parlay tickets in units (1 unit a ticket). Bet-at = the shortest price the page says to take, so it is the best case for following the page. Hard Rock's own same-game price isn't in the odds feed.

| Tickets | W-L | At bet-at price | At fair price | At Hard Rock's price |
|---|---|---|---|---|
| alt_parlays | 83-77 | +22.83u (+16.3%) over 140 | +13.14u (+8.2%) over 160 | n/a |
| cross_parlays | 18-18 | +0.38u (+1.0%) over 36 | -0.71u (-2.0%) over 36 | -2.0u (-100.0%) over 2 |

Gates: Soccer match result paused; Soccer Asian handicap paused; Soccer totals paused
