# MSUMI — Motherson Sumi Wiring India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 11 sessions; pivot ₹43.00 is 6.1% above the last close ₹40.51.** Does not qualify — fails clear uptrend, prior uptrend, second length, market new lows.

![weekly chart with the general market](../charts/MSUMI.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -13.2%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹40.51 | ₹53.59 | ₹32.70 | 24.4% | ₹38.28 | ₹38.42 | 14,694,900 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-19 | ₹41.25 |
| top +7% | 2026-11-20 | ₹42.95 |
| 2nd base low | 2026-12-07 | ₹39.77 |
| Pivot | 2026-11-23 | ₹43.00 |
| Last close | 2026-12-07 | ₹40.51 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-03): the left peak is 21.2% under the year's high ₹53.59 (2026-01-06) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-03): up 18.3% from ₹35.70 (2026-03-23) to ₹42.22 (2026-08-03) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 3.7%; the stock's usual weekly range 6.2%); ranges 10.7%, 4.0%, 6.7%, 2.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 30.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-11-19 over ₹40.25 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +6.7% over that pivot, to ₹42.95 on 2026-11-20 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹39.77 is 1.2% under the first base's pivot ₹40.25 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 11 sessions (2.2 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-08-03 | Breakout on 2026-11-19 over the pivot ₹40.25 on volume +143.6% vs normal; last close ₹40.51, +0.6% from the pivot | no | clear uptrend, prior uptrend, vs market |
| Double bottom | 2026-05-07 | Breakout on 2026-06-25 over the pivot ₹38.85 on volume +1958.9% vs normal; last close ₹40.51, +4.3% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, upper half, above 10wk, no wedge |
| Base on top of base | 2025-09-09 | Breakout on 2026-01-05 over the pivot ₹50.54 on volume +303.2% vs normal; last close ₹40.51, -19.8% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Cup with handle | 2025-11-20 | Breakout on 2025-12-19 over the pivot ₹46.74 on volume +1003.8% vs normal; last close ₹40.51, -13.3% from the pivot — since fallen below the base's last low | no | depth, vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
