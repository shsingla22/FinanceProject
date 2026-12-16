# PNB — Punjab National Bank

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-01-14 over the pivot ₹128.24 on volume +125.5% vs normal; last close ₹145.15, +13.2% from the pivot.** Qualifies — every core rule passes.

**§11:** +13.2% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/PNB.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +23.2%, Nifty 500 +2.9%, Nifty 100 +1.6%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2002-04-24 (24.6 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.09x the average day of the 10 weeks before them — about the same — week by week 1.27x → 1.01x → 0.84x (falling), while the price went -0.9%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (27,284,176 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 34,584,641 | 1.27x | +1.8% |
| 2026-12-11 | 5 | 27,547,764 | 1.01x | +1.2% |
| 2026-12-15 (in progress) | 2 | 22,955,831 | 0.84x | -3.8% |
| **The 3 weeks** | 12 | 29,714,474 | **1.09x** | **-0.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹145.15 | ₹156.49 | ₹98.50 | 7.2% | ₹137.49 | ₹120.33 | 30,364,186 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −10% | 2025-12-09 | ₹115.13 |
| base high ₹128.24 | 2026-01-05 | ₹128.24 |
| Pivot | 2026-01-05 | ₹128.24 |
| Breakout | 2026-01-14 | ₹128.68 |
| Last close | 2026-12-15 | ₹145.15 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 49.5% from ₹85.46 (2025-03-04) to ₹127.80 (2025-12-02) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 3.6%; the stock's usual weekly range 5.9%); ranges 5.6%, 2.8%, 2.6%, 7.3%, 4.9%, 8.8% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2025-12-19) traded 84.3% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 30 sessions (6.0 weeks) from 2025-12-02 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 10.2% from the base's high ₹128.24 to its low ₹115.13 (2025-12-09) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 10.2% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +5.2% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +21.8% from the double bottom pivot ₹104.95 (breakout 2025-05-30) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +125.5% against the 50-day average on 2026-01-14 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹128.68, +0.3% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 9.9% down from the top, 0.2 months from the start (2025-12-02) to the low (2025-12-09) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 6.0 weeks, 2025-12-02 to 2026-01-13 — a flat base of 5+ weeks | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2025-12-12), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 102 then 104 (first third = 100); +3.9% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-01-13) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-01-13: the stock +13.0%, the Nifty 500 +0.9% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +3.9% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-19 | Second base forming for 18 sessions; pivot ₹156.49 is 7.8% above the last close ₹145.15 (the same base also meets the ascending base and flat base rules) | no | short advance, second length, market new lows, consolidation, rs in base |
| Saucer with handle | 2026-02-23 | Breakout on 2026-11-05 over the pivot ₹125.22 on volume +94.7% vs normal; last close ₹145.15, +15.9% from the pivot | no | saucer shallow, no wedge |
| Base on top of base | 2026-10-19 | Breakout on 2026-11-05 over the pivot ₹125.22 on volume +94.7% vs normal; last close ₹145.15, +15.9% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs in base |
| Base on top of base | 2026-08-12 | Breakout on 2026-10-19 over the pivot ₹119.64 on volume +465.9% vs normal; last close ₹145.15, +21.3% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, rs recovery |
| Flat base | 2026-04-22 | Breakout on 2026-08-12 over the pivot ₹115.60 on volume +173.2% vs normal; last close ₹145.15, +25.6% from the pivot | no | clear uptrend, prior uptrend, rs recovery, rs outperform |
| Base on top of base | 2026-07-21 | Breakout on 2026-08-12 over the pivot ₹115.37 on volume +173.2% vs normal; last close ₹145.15, +25.8% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery, rs outperform |
| Cup with handle | 2026-04-22 | Breakout on 2026-07-20 over the pivot ₹110.50 on volume +510.0% vs normal; last close ₹145.15, +31.4% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, upper half, above 10wk, rs recovery, rs outperform |
| Double bottom | 2026-04-22 | Breakout on 2026-07-20 over the pivot ₹107.55 on volume +510.0% vs normal; last close ₹145.15, +35.0% from the pivot | no | clear uptrend, prior uptrend, vs market, second bottom, shakeout, upper half, above 10wk, rs recovery, rs outperform |
| Double bottom | 2026-01-19 | Breakout on 2026-02-20 over the pivot ₹129.01 on volume +67.4% vs normal; last close ₹145.15, +12.5% from the pivot | no | vs market, base length |
| Ascending base | 2025-06-09 | Breakout on 2026-01-14 over the pivot ₹127.80 on volume +125.5% vs normal; last close ₹145.15, +13.6% from the pivot | no | clear uptrend, three pullbacks, market pullbacks |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
