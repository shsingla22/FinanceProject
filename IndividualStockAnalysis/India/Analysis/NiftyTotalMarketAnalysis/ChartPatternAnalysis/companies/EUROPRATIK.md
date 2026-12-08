# EUROPRATIK — EURO PRATIK SALES LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 34 sessions; pivot ₹203.00 is 5.4% above the last close ₹192.64.** Does not qualify — fails clear uptrend, prior uptrend, flat depth.

![weekly chart with the general market](../charts/EUROPRATIK.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,151). It ranks 1,151 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -43.4%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹192.64 | ₹357.00 | ₹159.10 | 46.0% | ₹183.15 | ₹241.04 | 977,248 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −19% | 2026-10-27 | ₹165.20 |
| base high ₹203.00 | 2026-11-05 | ₹203.00 |
| Pivot | 2026-11-05 | ₹203.00 |
| Last close | 2026-12-07 | ₹192.64 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 48.1% under the year's high ₹390.00 (2025-11-17) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 27.3% from ₹159.10 (2026-10-15) to ₹202.50 (2026-10-19) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 5.9%; the stock's usual weekly range 9.9%); ranges 19.8%, 8.0%, 6.5%, 11.0%, 15.8%, 6.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 15.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 34 sessions (6.8 weeks) from 2026-10-19 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 18.6% from the base's high ₹203.00 to its low ₹165.20 (2026-10-27) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 18.6% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +2.8% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -22.4% from the double bottom pivot ₹261.00 (breakout 2026-04-22) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-07-03 | Breakout on 2026-08-10 over the pivot ₹321.00 on volume +90.1% vs normal; last close ₹192.64, -40.0% from the pivot | no | clear uptrend, vs market, base length |
| Double bottom | 2026-01-05 | Breakout on 2026-07-01 over the pivot ₹282.65 on volume +21.0% vs normal; last close ₹192.64, -31.8% from the pivot | no | clear uptrend, vs market, second bottom, breakout volume |
| Base on top of base | 2026-05-06 | Breakout on 2026-07-01 over the pivot ₹290.95 on volume +21.0% vs normal; last close ₹192.64, -33.8% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, market new lows, breakout volume |
| Double bottom | 2026-05-07 | Breakout on 2026-06-19 over the pivot ₹278.65 on volume -21.1% vs normal; last close ₹192.64, -30.9% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume |
| Double bottom | 2026-02-06 | Breakout on 2026-04-22 over the pivot ₹261.00 on volume -32.1% vs normal; last close ₹192.64, -26.2% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
