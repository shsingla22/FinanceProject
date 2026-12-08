# LLOYDSENT — Lloyds Enterprises Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 16 sessions; pivot ₹68.98 is 17.9% above the last close ₹58.51.** Does not qualify — fails clear uptrend, flat length, flat depth, sideways.

![weekly chart with the general market](../charts/LLOYDSENT.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +2.6%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹58.51 | ₹84.70 | ₹40.69 | 30.9% | ₹63.83 | ₹71.11 | 3,227,552 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹68.98 | 2026-11-13 | ₹68.98 |
| low −16% | 2026-12-07 | ₹58.00 |
| Pivot | 2026-11-13 | ₹68.98 |
| Last close | 2026-12-07 | ₹58.51 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 18.6% under the year's high ₹84.70 (2026-08-10) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 69.5% from ₹40.69 (2026-03-30) to ₹68.98 (2026-11-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 5 (range ≤ 5.9%; the stock's usual weekly range 9.9%); ranges 8.8%, 10.3%, 4.1%, 5.5%, 3.9% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 21.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 16 sessions (3.2 weeks) from 2026-11-13 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 15.9% from the base's high ₹68.98 to its low ₹58.00 (2026-12-07) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 15.9% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -11.4% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-06-18 | Breakout on 2026-07-20 over the pivot ₹81.50 on volume +247.4% vs normal; last close ₹58.51, -28.2% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Flat base | 2026-05-12 | Breakout on 2026-06-18 over the pivot ₹76.79 on volume +183.6% vs normal; last close ₹58.51, -23.8% from the pivot — since fallen below the base's last low | no | clear uptrend, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
