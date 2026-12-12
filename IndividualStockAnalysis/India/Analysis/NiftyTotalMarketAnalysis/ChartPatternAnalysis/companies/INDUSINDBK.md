# INDUSINDBK — IndusInd Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-07-03 over the pivot ₹957.90 on volume +60.0% vs normal; last close ₹937.50, -2.1% from the pivot.** Qualifies — every core rule passes.

**§11:** -2.1% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/INDUSINDBK.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +10.3%, Nifty 500 +2.0%, Nifty Midcap 150 +2.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1998-01-28 (28.9 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.89x the average day of the 10 weeks before them — about the same — week by week 0.80x → 1.05x → 0.68x (mixed), while the price went -6.5%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (3,505,128 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 2,807,024 | 0.80x | -4.4% |
| 2026-12-04 | 5 | 3,664,686 | 1.05x | -4.1% |
| 2026-12-08 (in progress) | 2 | 2,385,551 | 0.68x | +2.0% |
| **The 3 weeks** | 11 | 3,120,239 | **0.89x** | **-6.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹937.50 | ₹1,077.85 | ₹750.50 | 13.0% | ₹904.73 | ₹946.02 | 3,488,179 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹957.90 | 2026-05-08 | ₹957.90 |
| low −9% | 2026-05-18 | ₹870.20 |
| Pivot | 2026-05-08 | ₹957.90 |
| Breakout | 2026-07-03 | ₹974.35 |
| Last close | 2026-12-08 | ₹937.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 1.1% under the year's high ₹968.85 (2026-02-26); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 34.8% from ₹710.60 (2025-09-26) to ₹957.90 (2026-05-08) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.3%; the stock's usual weekly range 5.5%); ranges 3.3%, 4.6%, 5.1%, 3.5%, 5.1%, 7.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-05-15) traded 73.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 38 sessions (7.6 weeks) from 2026-05-08 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 9.2% from the base's high ₹957.90 to its low ₹870.20 (2026-05-18) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 9.2% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +2.8% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -0.2% from the cup with handle pivot ₹959.60 (breakout 2026-02-26) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +60.0% against the 50-day average on 2026-07-03 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹974.35, +1.7% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 9.2% down from the top, 0.3 months from the start (2026-05-08) to the low (2026-05-18) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 7.6 weeks, 2026-05-08 to 2026-07-02 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-05-15, 2026-06-05), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 100 (first third = 100); -1.4% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 1.8% under its 52-week high (2026-02-27) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-07-02: the stock +11.3%, the Nifty 500 -2.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +0.9% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-07-22 | Handle forming for 11 sessions; pivot ₹1,004.60 is 7.2% above the last close ₹937.50 | no | rounded, upper half, above 10wk, rs in base, rs outperform |
| Base on top of base | 2026-07-07 | Breakout on 2026-07-21 over the pivot ₹1,038.00 on volume +146.3% vs normal; last close ₹937.50, -9.7% from the pivot — since fallen below the base's last low | no | second length, market new lows, consolidation |
| Cup with handle | 2026-02-26 | Breakout on 2026-07-03 over the pivot ₹957.90 on volume +60.0% vs normal; last close ₹937.50, -2.1% from the pivot | no | handle length, no wedge |
| Cup with handle | 2026-01-19 | Breakout on 2026-02-26 over the pivot ₹959.60 on volume +127.9% vs normal; last close ₹937.50, -2.3% from the pivot | no | clear uptrend, depth, vs market, rounded, base length, upper half, no wedge |
| Saucer with handle | 2025-02-07 | Breakout on 2026-02-26 over the pivot ₹961.90 on volume +127.9% vs normal; last close ₹937.50, -2.5% from the pivot | no | clear uptrend, prior uptrend, saucer shallow, rounded, vs market, above 10wk, no wedge, heavy selling, three bottoms |
| Base on top of base | 2026-01-16 | Breakout on 2026-02-26 over the pivot ₹961.90 on volume +127.9% vs normal; last close ₹937.50, -2.5% from the pivot (the same base also meets the flat base rules) | no | clear uptrend |
| Flat base | 2025-11-13 | Breakout on 2026-01-02 over the pivot ₹892.35 on volume +67.9% vs normal; last close ₹937.50, +5.1% from the pivot | no | clear uptrend |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
