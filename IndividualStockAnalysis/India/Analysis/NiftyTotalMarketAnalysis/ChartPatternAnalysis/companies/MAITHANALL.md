# MAITHANALL — MAITHAN ALLOYS LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 18 sessions; pivot ₹865.10 is 5.1% above the last close ₹823.50.** Does not qualify — fails clear uptrend, prior uptrend, flat length.

![weekly chart with the general market](../charts/MAITHANALL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,049). It ranks 1,049 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -13.4%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹823.50 | ₹1,210.10 | ₹759.90 | 31.9% | ₹830.82 | ₹944.84 | 35,025 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹865.10 | 2026-11-11 | ₹865.10 |
| low −8% | 2026-11-25 | ₹792.75 |
| Pivot | 2026-11-11 | ₹865.10 |
| Last close | 2026-12-07 | ₹823.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 28.5% under the year's high ₹1,210.10 (2026-06-18) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 13.8% from ₹759.90 (2026-10-26) to ₹865.10 (2026-11-11) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 4.0%; the stock's usual weekly range 6.6%); ranges 4.1%, 4.5%, 5.1%, 5.2%, 1.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 96.7% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-11 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 8.4% from the base's high ₹865.10 to its low ₹792.75 (2026-11-25) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 8.4% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -0.8% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -16.6% from the double bottom pivot ₹1,037.40 (breakout 2026-06-02) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-08-11 | Breakout on 2026-09-02 over the pivot ₹1,013.40 on volume +1053.4% vs normal; last close ₹823.50, -18.7% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat length |
| Base on top of base | 2026-06-03 | Breakout on 2026-06-17 over the pivot ₹1,089.00 on volume +484.9% vs normal; last close ₹823.50, -24.4% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, second length, market new lows |
| Ascending base | 2026-03-20 | Breakout on 2026-06-03 over the pivot ₹1,059.00 on volume +155.3% vs normal; last close ₹823.50, -22.2% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, three pullbacks, higher lows, market pullbacks |
| Double bottom | 2026-04-17 | Breakout on 2026-06-02 over the pivot ₹1,037.40 on volume +53.4% vs normal; last close ₹823.50, -20.6% from the pivot | no | clear uptrend, prior uptrend, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
