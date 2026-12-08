# KAYNES — Kaynes Technology India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-08-26 over the pivot ₹3,996.50 on volume +26.9% vs normal; last close ₹2,723.00, -31.9% from the pivot — since fallen below the base's last low.** Does not qualify — fails clear uptrend, flat length, breakout volume.

![weekly chart with the general market](../charts/KAYNES.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -49.2%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,723.00 | ₹5,529.00 | ₹2,672.40 | 50.7% | ₹3,066.19 | ₹3,329.55 | 1,272,124 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −12% | 2026-08-10 | ₹3,535.00 |
| base high ₹3,996.50 | 2026-08-25 | ₹3,996.50 |
| Pivot | 2026-08-25 | ₹3,996.50 |
| Breakout | 2026-08-26 | ₹4,032.00 |
| Last close | 2026-12-07 | ₹2,723.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 48.6% under the year's high ₹7,705.00 (2025-10-07) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 32.3% from ₹2,995.00 (2026-05-20) to ₹3,963.20 (2026-08-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 5.1%; the stock's usual weekly range 8.5%); ranges 5.3%, 9.1%, 7.3%, 8.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-21) traded 79.2% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-08-14) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 15 sessions (3.0 weeks) from 2026-08-05 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 11.5% from the base's high ₹3,996.50 to its low ₹3,535.00 (2026-08-10) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 11.5% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +0.9% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +26.9% against the 50-day average on 2026-08-26 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹4,032.00, +0.9% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-04-22 | Breakout on 2026-05-08 over the pivot ₹4,476.20 on volume +11.6% vs normal; last close ₹2,723.00, -39.2% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, second length, market new lows, breakout volume |
| Flat base | 2026-02-11 | Breakout on 2026-04-16 over the pivot ₹4,177.00 on volume +33.2% vs normal; last close ₹2,723.00, -34.8% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat depth, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
