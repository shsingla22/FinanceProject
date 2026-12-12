# NLCINDIA — NLC India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-04-01 over the pivot ₹276.90 on volume +126.3% vs normal; last close ₹229.43, -17.1% from the pivot — since fallen below the base's last low.** Qualifies — every core rule passes.

**§11:** -17.1% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/NLCINDIA.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -5.0%, Nifty 500 +2.0%, Nifty Midcap 150 +2.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2000-08-23 (26.3 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.98x the average day of the 10 weeks before them — about the same — week by week 1.90x → 0.43x → 0.51x (mixed), while the price went -1.9%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,757,367 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 3,331,377 | 1.90x | +1.2% |
| 2026-12-04 | 5 | 763,427 | 0.43x | -3.1% |
| 2026-12-08 (in progress) | 2 | 897,138 | 0.51x | +0.1% |
| **The 3 weeks** | 11 | 1,721,538 | **0.98x** | **-1.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹229.43 | ₹387.80 | ₹222.30 | 40.8% | ₹236.18 | ₹276.85 | 1,767,053 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹276.90 | 2026-01-07 | ₹276.90 |
| low −15% | 2026-03-09 | ₹236.00 |
| Pivot | 2026-01-07 | ₹276.90 |
| Breakout | 2026-04-01 | ₹283.20 |
| Last close | 2026-12-08 | ₹229.43 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 5.2% under the year's high ₹292.20 (2025-10-07); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 48.8% from ₹186.03 (2025-02-17) to ₹276.90 (2026-01-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.1%; the stock's usual weekly range 6.9%); ranges 3.6%, 7.9%, 15.0%, 7.1%, 8.5%, 7.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-03-06) traded 78.5% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-03-13); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 56 sessions (11.2 weeks) from 2026-01-07 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 14.8% from the base's high ₹276.90 to its low ₹236.00 (2026-03-09) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 14.8% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +2.4% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +18.3% from the double bottom pivot ₹233.99 (breakout 2025-07-16) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +126.3% against the 50-day average on 2026-04-01 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹283.20, +2.3% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.8% down from the top, 2.0 months from the start (2026-01-07) to the low (2026-03-09) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 11.2 weeks, 2026-01-07 to 2026-03-30 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-01-16, 2026-03-06), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 103 then 116 (first third = 100); +21.7% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-03-30) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-03-30: the stock -4.2%, the Nifty 500 -11.4% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +15.5% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-09-09 | Handle forming for 23 sessions; pivot ₹254.90 is 11.1% above the last close ₹229.43 | no | clear uptrend, prior uptrend, vs market, rounded, upper half, above 10wk, handle drop, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-09-09 | Right side of the W forming for 61 sessions; pivot ₹258.25 is 12.6% above the last close ₹229.43 | no | clear uptrend, prior uptrend, vs market, second bottom, handle length, upper half, above 10wk, handle drop, rs in base, rs recovery, rs outperform |
| Flat base | 2026-11-05 | Flat base forming for 23 sessions; pivot ₹254.90 is 11.1% above the last close ₹229.43 | no | clear uptrend, prior uptrend, flat length, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-04-16 | Breakout on 2026-05-14 over the pivot ₹336.50 on volume +1691.1% vs normal; last close ₹229.43, -31.8% from the pivot — since fallen below the base's last low | no | second length, market new lows, consolidation |
| Ascending base | 2026-03-05 | Breakout on 2026-04-16 over the pivot ₹285.85 on volume +1775.5% vs normal; last close ₹229.43, -19.7% from the pivot — since fallen below the base's last low | no | three pullbacks, market pullbacks |
| Cup with handle | 2025-10-07 | Breakout on 2026-04-01 over the pivot ₹276.90 on volume +126.3% vs normal; last close ₹229.43, -17.1% from the pivot — since fallen below the base's last low | no | vs market, handle length, upper half, above 10wk, no wedge, handle drop |
| Double bottom | 2025-10-07 | Breakout on 2026-04-01 over the pivot ₹276.90 on volume +126.3% vs normal; last close ₹229.43, -17.1% from the pivot | no | vs market, second bottom |
| Double bottom | 2026-01-07 | Breakout on 2026-03-20 over the pivot ₹265.90 on volume +108.7% vs normal; last close ₹229.43, -13.7% from the pivot | no | vs market, base length, second bottom |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
