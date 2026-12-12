# STYRENIX — Styrenix Performance Materials Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 20 sessions; pivot ₹1,925.40 is 8.3% above the last close ₹1,777.60.** Does not qualify — fails clear uptrend, prior uptrend, flat length, rs recovery, rs outperform.

![weekly chart with the general market](../charts/STYRENIX.png)

**The market around it.** It ranks 949 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -14.2%, Nifty 500 +1.6%, Nifty Microcap 250 +11.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-03-29 (31.7 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.70x the average day of the 10 weeks before them — lighter — week by week 0.55x → 0.70x → 0.82x (rising), while the price went -3.1%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (36,090 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 19,940 | 0.55x | -5.4% |
| 2026-12-04 | 5 | 25,206 | 0.70x | -0.2% |
| 2026-12-11 | 5 | 29,452 | 0.82x | +2.7% |
| **The 3 weeks** | 14 | 25,218 | **0.70x** | **-3.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,777.60 | ₹2,653.00 | ₹1,695.00 | 33.0% | ₹1,859.29 | ₹2,090.25 | 34,466 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹1,925.40 | 2026-11-13 | ₹1,925.40 |
| low −12% | 2026-12-04 | ₹1,695.00 |
| Pivot | 2026-11-13 | ₹1,925.40 |
| Last close | 2026-12-11 | ₹1,777.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 27.4% under the year's high ₹2,653.00 (2026-08-04) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 11.9% from ₹1,720.00 (2026-10-28) to ₹1,925.40 (2026-11-13) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 3.9%; the stock's usual weekly range 6.4%); ranges 4.9%, 4.1%, 6.1%, 4.1%, 7.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 76.5% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 20 sessions (4.0 weeks) from 2026-11-13 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 12.0% from the base's high ₹1,925.40 to its low ₹1,695.00 (2026-12-04) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 12.0% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -5.2% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -19.1% from the double bottom pivot ₹2,379.70 (breakout 2026-06-22) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 12.0% down from the top, 0.7 months from the start (2026-11-13) to the low (2026-12-04) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.0 weeks, 2026-11-13 to 2026-12-11 — a square box (4–7 weeks, 12.0% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 93 then 94 (first third = 100); -7.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 32.8% over 19 weeks (2026-07-24 → 2026-12-04) and has improved for 1 weeks since; still 31.5% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock -16.0%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -8.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Saucer with handle | 2025-10-21 | Breakout on 2026-07-21 over the pivot ₹2,440.20 on volume +1342.2% vs normal; last close ₹1,777.60, -27.2% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, saucer shallow, handle length, upper half, above 10wk, rs recovery |
| Base on top of base | 2026-06-22 | Breakout on 2026-07-21 over the pivot ₹2,424.00 on volume +1342.2% vs normal; last close ₹1,777.60, -26.7% from the pivot — since fallen below the base's last low (another base of the same kind, from 2026-04-24, broke out the same day) | no | clear uptrend, market new lows, rs recovery |
| Double bottom | 2026-04-27 | Breakout on 2026-06-22 over the pivot ₹2,379.70 on volume +89.4% vs normal; last close ₹1,777.60, -25.3% from the pivot | no | clear uptrend, depth, vs market, base length, rs recovery |
| Base on top of base | 2026-03-11 | Breakout on 2026-04-13 over the pivot ₹2,105.00 on volume +112.9% vs normal; last close ₹1,777.60, -15.6% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top, rs recovery, rs outperform |
| Flat base | 2026-02-10 | Breakout on 2026-03-11 over the pivot ₹2,025.00 on volume +204.7% vs normal; last close ₹1,777.60, -12.2% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat length, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
