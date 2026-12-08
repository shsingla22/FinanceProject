# EXICOM — EXICOM TELE SYSTEMS LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 22 sessions; pivot ₹148.84 is 13.6% above the last close ₹130.98.** Does not qualify — fails clear uptrend, flat length, flat depth.

![weekly chart with the general market](../charts/EXICOM.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,135). It ranks 1,135 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +20.4%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹130.98 | ₹189.17 | ₹75.60 | 30.8% | ₹133.84 | ₹152.15 | 867,663 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹148.84 | 2026-11-05 | ₹148.84 |
| low −18% | 2026-11-25 | ₹122.45 |
| Pivot | 2026-11-05 | ₹148.84 |
| Last close | 2026-12-07 | ₹130.98 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 21.3% under the year's high ₹189.17 (2026-09-08) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 96.9% from ₹75.60 (2026-03-30) to ₹148.84 (2026-11-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 7.0%; the stock's usual weekly range 11.6%); ranges 17.5%, 7.9%, 10.6%, 7.6%, 16.5%, 3.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 29.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 22 sessions (4.4 weeks) from 2026-11-05 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 17.7% from the base's high ₹148.84 to its low ₹122.45 (2026-11-25) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 17.7% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -9.2% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -15.3% from the double bottom pivot ₹175.70 (breakout 2026-07-21) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-05-22 | Breakout on 2026-09-07 over the pivot ₹182.90 on volume +114.6% vs normal; last close ₹130.98, -28.4% from the pivot | no | clear uptrend, short advance, market new lows |
| Double bottom | 2026-06-22 | Breakout on 2026-07-21 over the pivot ₹175.70 on volume -20.6% vs normal; last close ₹130.98, -25.5% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, second bottom, upper half, breakout volume |
| Flat base | 2026-04-23 | Breakout on 2026-05-21 over the pivot ₹127.80 on volume +1266.6% vs normal; last close ₹130.98, +2.5% from the pivot | no | clear uptrend, flat length, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
