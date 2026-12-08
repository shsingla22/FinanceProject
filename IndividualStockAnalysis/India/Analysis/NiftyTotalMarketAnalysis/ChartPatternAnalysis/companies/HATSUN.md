# HATSUN — HATSUN AGRO PRODUCT LTD.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 42 sessions; pivot ₹1,236.00 is 3.6% above the last close ₹1,192.70.** Does not qualify — fails clear uptrend, flat depth.

![weekly chart with the general market](../charts/HATSUN.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 311). Its size segment is the Nifty Smallcap 250. Over the last year: the stock +15.4%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,192.70 | ₹1,349.70 | ₹855.30 | 11.6% | ₹1,081.46 | ₹1,023.11 | 104,211 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −22% | 2026-10-28 | ₹958.40 |
| base high ₹1,236.00 | 2026-12-02 | ₹1,236.00 |
| Pivot | 2026-12-02 | ₹1,236.00 |
| Last close | 2026-12-07 | ₹1,192.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 11.3% under the year's high ₹1,349.70 (2026-09-15) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 39.9% from ₹855.30 (2026-01-30) to ₹1,196.90 (2026-10-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.8%; the stock's usual weekly range 6.4%); ranges 9.6%, 8.5%, 5.4%, 6.0%, 15.4%, 7.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-20) traded 21.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 42 sessions (8.4 weeks) from 2026-10-07 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 22.5% from the base's high ₹1,236.00 to its low ₹958.40 (2026-10-28) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 22.5% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -1.0% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +22.4% from the double bottom pivot ₹978.00 (breakout 2026-08-14) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-28 | Breakout on 2026-09-11 over the pivot ₹1,222.00 on volume +60.9% vs normal; last close ₹1,192.70, -2.4% from the pivot | no | clear uptrend, prior uptrend, short advance, second length, market new lows |
| Base on top of base | 2026-04-22 | Breakout on 2026-08-24 over the pivot ₹1,023.95 on volume +557.3% vs normal; last close ₹1,192.70, +16.5% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top, market new lows |
| Double bottom | 2026-04-23 | Breakout on 2026-08-14 over the pivot ₹978.00 on volume +137.6% vs normal; last close ₹1,192.70, +22.0% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, handle length, upper half, above 10wk |
| Base on top of base | 2026-03-19 | Breakout on 2026-04-22 over the pivot ₹1,008.90 on volume +65.5% vs normal; last close ₹1,192.70, +18.2% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top |
| Flat base | 2026-01-19 | Breakout on 2026-03-19 over the pivot ₹988.80 on volume +10.9% vs normal; last close ₹1,192.70, +20.6% from the pivot | no | clear uptrend, prior uptrend, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
