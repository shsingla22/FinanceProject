# GREENLAM — GREENLAM INDUSTRIES LTD.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 13 sessions; pivot ₹242.00 is 7.1% above the last close ₹226.04.** Does not qualify — fails clear uptrend, prior uptrend, second length, market new lows.

![weekly chart with the general market](../charts/GREENLAM.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 783). It ranks 783 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -11.7%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹226.04 | ₹278.55 | ₹195.61 | 18.9% | ₹215.59 | ₹235.84 | 263,976 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-18 | ₹228.03 |
| top +6% | 2026-11-18 | ₹231.70 |
| 2nd base low | 2026-11-25 | ₹212.58 |
| Pivot | 2026-12-03 | ₹242.00 |
| Last close | 2026-12-07 | ₹226.04 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-10-22): the left peak is 21.4% under the year's high ₹278.55 (2026-08-06) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-10-22): up 10.8% from ₹197.59 (2026-03-30) to ₹218.88 (2026-10-22) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 4.6%; the stock's usual weekly range 7.6%); ranges 16.7%, 7.4%, 13.0%, 2.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 23.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-20); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-11-18 over ₹218.88 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +5.9% over that pivot, to ₹231.70 on 2026-11-18 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹212.58 is 2.9% under the first base's pivot ₹218.88 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 13 sessions (2.6 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-10-22 | Breakout on 2026-11-18 over the pivot ₹218.88 on volume +11153.7% vs normal; last close ₹226.04, +3.3% from the pivot | no | clear uptrend, prior uptrend, flat length |
| Cup with handle | 2026-05-25 | Breakout on 2026-08-06 over the pivot ₹273.00 on volume +95.9% vs normal; last close ₹226.04, -17.2% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |
| Cup with handle | 2026-07-06 | Breakout on 2026-08-05 over the pivot ₹264.95 on volume +143.2% vs normal; last close ₹226.04, -14.7% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk |
| Double bottom | 2026-07-06 | Breakout on 2026-08-05 over the pivot ₹264.95 on volume +143.2% vs normal; last close ₹226.04, -14.7% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, second bottom, upper half, above 10wk |
| Double bottom | 2025-09-16 | Breakout on 2026-01-05 over the pivot ₹258.65 on volume +54.1% vs normal; last close ₹226.04, -12.6% from the pivot — since fallen below the base's last low (another base of the same kind, from 2025-11-13, broke out the same day) | no | clear uptrend, vs market, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
