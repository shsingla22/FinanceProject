# PIDILITIND — Pidilite Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-12-11 over the pivot ₹1,630.00 on volume +24.8% vs normal; last close ₹1,636.00, +0.4% from the pivot.** Does not qualify — fails second length, market new lows, breakout volume, consolidation, rs outperform.

**§11:** +0.4% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/PIDILITIND.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +12.1%, Nifty 500 +2.9%, Nifty 100 +1.6%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-03-29 (31.7 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.27x the average day of the 10 weeks before them — heavier — week by week 1.18x → 1.40x → 1.18x (mixed), while the price went +2.6%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (856,939 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 1,010,805 | 1.18x | -2.4% |
| 2026-12-11 | 5 | 1,198,804 | 1.40x | +5.2% |
| 2026-12-15 (in progress) | 2 | 1,014,320 | 1.18x | -0.1% |
| **The 3 weeks** | 12 | 1,089,724 | **1.27x** | **+2.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,636.00 | ₹1,707.50 | ₹1,259.00 | 4.2% | ₹1,560.12 | ₹1,569.37 | 926,301 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-20 | ₹1,620.00 |
| top +1% | 2026-11-20 | ₹1,620.00 |
| 2nd base low | 2026-12-07 | ₹1,533.00 |
| Pivot | 2026-11-23 | ₹1,630.00 |
| Breakout | 2026-12-11 | ₹1,638.00 |
| Last close | 2026-12-15 | ₹1,636.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-14): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-14): up 35.6% from ₹1,259.00 (2026-04-06) to ₹1,707.50 (2026-08-14) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 2.4%; the stock's usual weekly range 3.9%); ranges 6.4%, 4.0%, 3.8%, 6.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-20) traded 97.4% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-11-20 over ₹1,609.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +0.7% over that pivot, to ₹1,620.00 on 2026-11-20 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,533.00 is 4.7% under the first base's pivot ₹1,609.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 14 sessions (2.8 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-12-11 the stock did not close at a 52-week high; the Nifty 500 stood 0.7% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +24.8% against the 50-day average on 2026-12-11 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,638.00, +0.5% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 5.4% down from the top, 0.6 months from the start (2026-11-20) to the low (2026-12-07) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.8 weeks, 2026-11-20 to 2026-12-10 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20, 2026-12-10), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 99 (first third = 100); -1.3% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 7.5% under its 52-week high (2026-08-14) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-10: the stock +6.2%, the Nifty 500 +8.4% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -0.6% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-08-14 | Breakout on 2026-11-20 over the pivot ₹1,609.00 on volume +42.5% vs normal; last close ₹1,636.00, +1.7% from the pivot | no | rounded, upper half, rs in base |
| Double bottom | 2026-08-14 | Breakout on 2026-11-20 over the pivot ₹1,609.00 on volume +42.5% vs normal; last close ₹1,636.00, +1.7% from the pivot | no | second bottom, upper half, rs in base |
| Flat base | 2026-07-07 | Breakout on 2026-08-03 over the pivot ₹1,637.90 on volume -28.0% vs normal; last close ₹1,636.00, -0.1% from the pivot | no | prior uptrend, flat length, breakout volume, consolidation |
| Base on top of base | 2026-04-22 | Breakout on 2026-05-07 over the pivot ₹1,426.00 on volume +62.7% vs normal; last close ₹1,636.00, +14.7% from the pivot | no | prior uptrend, second length, market new lows, consolidation, rs outperform |
| Cup with handle | 2025-11-24 | Breakout on 2026-04-21 over the pivot ₹1,400.40 on volume -17.6% vs normal; last close ₹1,636.00, +16.8% from the pivot | no | prior uptrend, rounded, upper half, above 10wk, no wedge, breakout volume, rs outperform |
| Cup with handle | 2025-09-03 | Breakout on 2026-02-26 over the pivot ₹1,506.00 on volume +15.6% vs normal; last close ₹1,636.00, +8.6% from the pivot | no | prior uptrend, depth, rounded, shakeout, upper half, above 10wk, no wedge, breakout volume, rs outperform |
| Double bottom | 2025-09-03 | Breakout on 2026-02-26 over the pivot ₹1,506.00 on volume +15.6% vs normal; last close ₹1,636.00, +8.6% from the pivot | no | prior uptrend, depth, shakeout, upper half, above 10wk, no wedge, breakout volume, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
