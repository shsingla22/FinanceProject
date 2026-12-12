# OFSS — Oracle Financial Services Software Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 23 sessions; pivot ₹10,358.00 is 6.8% above the last close ₹9,700.00.** Does not qualify — fails clear uptrend, flat length, rs recovery, rs outperform.

![weekly chart with the general market](../charts/OFSS.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +19.8%, Nifty 500 +2.0%, Nifty Midcap 150 +2.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2002-06-28 (24.4 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.03x the average day of the 10 weeks before them — about the same — week by week 1.18x → 1.03x → 0.73x (falling), while the price went -0.7%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (208,685 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 247,271 | 1.18x | -5.3% |
| 2026-12-04 | 5 | 214,587 | 1.03x | +2.2% |
| 2026-12-08 (in progress) | 2 | 152,096 | 0.73x | +2.6% |
| **The 3 weeks** | 11 | 215,110 | **1.03x** | **-0.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹9,700.00 | ₹12,540.00 | ₹6,234.50 | 22.7% | ₹9,878.55 | ₹10,637.12 | 204,730 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹10,358.00 | 2026-11-05 | ₹10,358.00 |
| low −11% | 2026-11-25 | ₹9,200.50 |
| Pivot | 2026-11-05 | ₹10,358.00 |
| Last close | 2026-12-08 | ₹9,700.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 17.4% under the year's high ₹12,540.00 (2026-08-31) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 66.1% from ₹6,234.50 (2026-03-17) to ₹10,358.00 (2026-11-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.8%; the stock's usual weekly range 6.4%); ranges 6.1%, 3.2%, 4.5%, 8.1%, 7.0%, 4.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 40.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 23 sessions (4.6 weeks) from 2026-11-05 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 11.2% from the base's high ₹10,358.00 to its low ₹9,200.50 (2026-11-25) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 11.2% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -6.8% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -11.4% from the cup with handle pivot ₹11,695.00 (breakout 2026-08-05) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 11.2% down from the top, 0.7 months from the start (2026-11-05) to the low (2026-11-25) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.6 weeks, 2026-11-05 to 2026-12-08 — a square box (4–7 weeks, 11.2% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 93 then 93 (first third = 100); -7.5% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 25.8% over 10 weeks (2026-09-18 → 2026-11-27) and has improved for 2 weeks since; still 23.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -0.6%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -12.5% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-05 | Breakout on 2026-08-28 over the pivot ₹12,060.00 on volume +17.9% vs normal; last close ₹9,700.00, -19.6% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | second length, market new lows, breakout volume, consolidation |
| Cup with handle | 2026-07-20 | Breakout on 2026-08-05 over the pivot ₹11,695.00 on volume -38.1% vs normal; last close ₹9,700.00, -17.1% from the pivot — since fallen below the base's last low | no | vs market, rounded, base length, shakeout, upper half, no wedge, breakout volume, consolidation |
| Base on top of base | 2026-06-25 | Breakout on 2026-07-10 over the pivot ₹11,360.00 on volume +50.5% vs normal; last close ₹9,700.00, -14.6% from the pivot — since fallen below the base's last low | no | clear uptrend, second length, market new lows, consolidation |
| Base on top of base | 2026-05-27 | Breakout on 2026-06-25 over the pivot ₹10,584.50 on volume +215.0% vs normal; last close ₹9,700.00, -8.4% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Flat base | 2026-05-04 | Breakout on 2026-05-27 over the pivot ₹9,999.00 on volume +50.1% vs normal; last close ₹9,700.00, -3.0% from the pivot | no | clear uptrend, flat length, consolidation |
| Flat base | 2026-03-11 | Breakout on 2026-04-07 over the pivot ₹7,062.00 on volume -11.3% vs normal; last close ₹9,700.00, +37.4% from the pivot | no | clear uptrend, prior uptrend, flat length, breakout volume, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
