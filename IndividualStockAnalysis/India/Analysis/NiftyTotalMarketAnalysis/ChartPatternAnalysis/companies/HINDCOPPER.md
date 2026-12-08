# HINDCOPPER — Hindustan Copper Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 17 sessions; pivot ₹466.80 is 14.5% above the last close ₹407.65.** Does not qualify — fails clear uptrend, flat length.

![weekly chart with the general market](../charts/HINDCOPPER.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +20.1%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹407.65 | ₹760.05 | ₹331.25 | 46.4% | ₹424.94 | ₹483.11 | 5,206,108 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹466.80 | 2026-11-12 | ₹466.80 |
| low −15% | 2026-11-25 | ₹398.00 |
| Pivot | 2026-11-12 | ₹466.80 |
| Last close | 2026-12-07 | ₹407.65 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 38.6% under the year's high ₹760.05 (2026-01-29) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 51.3% from ₹308.50 (2025-11-24) to ₹466.80 (2026-11-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 5.0%; the stock's usual weekly range 8.3%); ranges 9.0%, 7.6%, 6.4%, 5.3%, 1.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 10.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-12 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 14.7% from the base's high ₹466.80 to its low ₹398.00 (2026-11-25) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 14.7% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -8.0% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-04-17 | Breakout on 2026-05-13 over the pivot ₹592.30 on volume +83.0% vs normal; last close ₹407.65, -31.2% from the pivot — since fallen below the base's last low | no | clear uptrend, flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
