# IIFL — IIFL Finance Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 18 sessions; pivot ₹694.40 is 28.4% above the last close ₹540.75.** Does not qualify — fails on top, second length, market new lows.

![weekly chart with the general market](../charts/IIFL.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -7.9%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹540.75 | ₹705.00 | ₹409.10 | 23.3% | ₹583.56 | ₹575.69 | 5,683,057 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-08 | ₹629.75 |
| top +10% | 2026-11-11 | ₹694.40 |
| 2nd base low | 2026-12-07 | ₹538.15 |
| Pivot | 2026-11-11 | ₹694.40 |
| Last close | 2026-12-07 | ₹540.75 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-24): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-24): up 72.3% from ₹409.10 (2026-04-27) to ₹705.00 (2026-08-24) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 4.4%; the stock's usual weekly range 7.3%); ranges 12.3%, 11.8%, 5.6%, 11.9%, 4.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 5.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13); 1 such down week(s) (2026-11-20) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-11-08 over ₹628.50 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +10.5% over that pivot, to ₹694.40 on 2026-11-11 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹538.15 is 14.4% under the first base's pivot ₹628.50 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 18 sessions (3.6 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-24 | Breakout on 2026-11-08 over the pivot ₹628.50 on volume -82.4% vs normal; last close ₹540.75, -14.0% from the pivot | no | base length, upper half, above 10wk, no wedge, handle drop, breakout volume |
| Saucer with handle | 2026-01-06 | Breakout on 2026-08-10 over the pivot ₹623.00 on volume -45.5% vs normal; last close ₹540.75, -13.2% from the pivot — since fallen below the base's last low | no | saucer shallow, vs market, shakeout, breakout volume |
| Base on top of base | 2026-06-04 | Breakout on 2026-07-10 over the pivot ₹548.35 on volume -48.9% vs normal; last close ₹540.75, -1.4% from the pivot | no | clear uptrend, market new lows, breakout volume |
| Flat base | 2026-04-16 | Breakout on 2026-06-04 over the pivot ₹502.50 on volume +117.4% vs normal; last close ₹540.75, +7.6% from the pivot | no | clear uptrend, flat depth |
| Flat base | 2025-12-01 | Breakout on 2025-12-24 over the pivot ₹592.80 on volume +262.6% vs normal; last close ₹540.75, -8.8% from the pivot — since fallen below the base's last low | no | flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
