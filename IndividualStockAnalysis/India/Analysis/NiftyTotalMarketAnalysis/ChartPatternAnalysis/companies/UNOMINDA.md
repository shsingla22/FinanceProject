# UNOMINDA — UNO Minda Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-11-05 over the pivot ₹1,307.50 on volume +791.4% vs normal; last close ₹1,451.60, +11.0% from the pivot.** Does not qualify — fails on top, rs in base.

**§11:** +11.0% from the pivot, its RS line at a 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/UNOMINDA.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +17.9%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2007-02-02 (19.9 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.97x the average day of the 10 weeks before them — about the same — week by week 1.22x → 0.66x → 1.08x (mixed), while the price went +7.2%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,011,092 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 1,235,722 | 1.22x | +4.1% |
| 2026-12-11 | 5 | 671,994 | 0.66x | +1.9% |
| 2026-12-15 (in progress) | 2 | 1,093,645 | 1.08x | +1.1% |
| **The 3 weeks** | 12 | 977,156 | **0.97x** | **+7.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,451.60 | ₹1,475.70 | ₹994.00 | 1.6% | ₹1,298.28 | ₹1,215.90 | 1,075,849 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-08-03 | ₹1,210.00 |
| top +9% | 2026-08-07 | ₹1,292.10 |
| 2nd base low | 2026-10-23 | ₹1,030.00 |
| Pivot | 2026-09-01 | ₹1,307.50 |
| Breakout | 2026-11-05 | ₹1,335.00 |
| Last close | 2026-12-15 | ₹1,451.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-01-05): the left peak is 2.0% under the year's high ₹1,382.00 (2025-10-07); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-01-05): up 76.5% from ₹767.60 (2025-04-07) to ₹1,355.00 (2026-01-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.7%; the stock's usual weekly range 6.1%); ranges 10.4%, 3.9%, 3.4%, 8.1%, 7.3%, 20.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 39.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-07, 2026-11-08); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-08-03 over ₹1,189.70 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +8.6% over that pivot, to ₹1,292.10 on 2026-08-07 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,030.00 is 13.4% under the first base's pivot ₹1,189.70 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 61 sessions (12.2 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-11-05 the stock did not close at a 52-week high; the Nifty 500 stood 3.6% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +791.4% against the 50-day average on 2026-11-05 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,335.00, +2.1% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 20.3% down from the top, 2.5 months from the start (2026-08-07) to the low (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 12.2 weeks, 2026-08-07 to 2026-11-04 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-09), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 94 (first third = 100); -3.0% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 6.5% under its 52-week high (2026-09-18) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-11-04: the stock +10.1%, the Nifty 500 -0.2% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -2.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-01-05 | Breakout on 2026-08-03 over the pivot ₹1,189.70 on volume +10.5% vs normal; last close ₹1,451.60, +22.0% from the pivot | no | base length, second bottom, breakout volume, rs in base, rs recovery |
| Base on top of base | 2026-05-08 | Breakout on 2026-08-03 over the pivot ₹1,189.70 on volume +10.5% vs normal; last close ₹1,451.60, +22.0% from the pivot (the same base also meets the flat base rules) (another base of the same kind, from 2026-07-09, broke out the same day) | no | on top, market new lows, breakout volume, rs recovery |
| Double bottom | 2026-05-08 | Breakout on 2026-07-09 over the pivot ₹1,136.80 on volume +8.1% vs normal; last close ₹1,451.60, +27.7% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume, rs recovery, rs outperform |
| Cup with handle | 2026-02-12 | Breakout on 2026-05-08 over the pivot ₹1,165.00 on volume +9.8% vs normal; last close ₹1,451.60, +24.6% from the pivot | no | upper half, above 10wk, no wedge, breakout volume, rs in base, rs recovery, rs outperform |
| Ascending base | 2026-03-10 | Breakout on 2026-05-08 over the pivot ₹1,165.00 on volume +9.8% vs normal; last close ₹1,451.60, +24.6% from the pivot | no | clear uptrend, three pullbacks, market pullbacks, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
