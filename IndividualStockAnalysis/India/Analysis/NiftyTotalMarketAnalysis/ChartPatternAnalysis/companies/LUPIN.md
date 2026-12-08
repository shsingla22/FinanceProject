# LUPIN — Lupin Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-11-30 over the pivot ₹2,062.10 on volume +276.1% vs normal; last close ₹2,100.10, +1.8% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, flat length.

![weekly chart with the general market](../charts/LUPIN.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +0.9%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,100.10 | ₹2,529.50 | ₹1,892.90 | 17.0% | ₹2,005.24 | ₹2,181.40 | 819,130 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹2,062.10 | 2026-11-04 | ₹2,062.10 |
| low −6% | 2026-11-05 | ₹1,944.10 |
| Pivot | 2026-11-04 | ₹2,062.10 |
| Breakout | 2026-11-30 | ₹2,111.00 |
| Last close | 2026-12-07 | ₹2,100.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 18.5% under the year's high ₹2,529.50 (2026-07-16) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 8.9% from ₹1,892.90 (2026-10-23) to ₹2,062.10 (2026-11-04) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 2.4%; the stock's usual weekly range 4.0%); ranges 5.9%, 2.8%, 3.4%, 3.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-20) traded 86.3% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-11-08) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-04 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 5.7% from the base's high ₹2,062.10 to its low ₹1,944.10 (2026-11-05) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 5.7% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -0.1% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +276.1% against the 50-day average on 2026-11-30 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹2,111.00, +2.4% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-02-26 | Breakout on 2026-05-06 over the pivot ₹2,381.00 on volume +182.1% vs normal; last close ₹2,100.10, -11.8% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | prior uptrend |
| Ascending base | 2025-04-03 | Breakout on 2026-05-06 over the pivot ₹2,377.60 on volume +182.1% vs normal; last close ₹2,100.10, -11.7% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks |
| Flat base | 2026-01-07 | Breakout on 2026-02-17 over the pivot ₹2,244.50 on volume +15.7% vs normal; last close ₹2,100.10, -6.4% from the pivot | no | prior uptrend, breakout volume |
| Base on top of base | 2025-12-12 | Breakout on 2026-01-06 over the pivot ₹2,146.90 on volume +95.2% vs normal; last close ₹2,100.10, -2.2% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows |
| Cup with handle | 2025-06-12 | Breakout on 2025-12-12 over the pivot ₹2,107.40 on volume -47.3% vs normal; last close ₹2,100.10, -0.3% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, rounded, breakout volume |
| Double bottom | 2025-04-03 | Breakout on 2025-12-12 over the pivot ₹2,107.40 on volume -47.3% vs normal; last close ₹2,100.10, -0.3% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, breakout volume |
| Base on top of base | 2025-09-12 | Breakout on 2025-12-12 over the pivot ₹2,107.40 on volume -47.3% vs normal; last close ₹2,100.10, -0.3% from the pivot | no | clear uptrend, prior uptrend, market new lows, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
