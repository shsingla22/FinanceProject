# GODREJIND — Godrej Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 16 sessions; pivot ₹1,177.80 is 13.8% above the last close ₹1,034.70 (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, second length, market new lows.

![weekly chart with the general market](../charts/GODREJIND.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -1.7%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,034.70 | ₹1,443.00 | ₹744.20 | 28.3% | ₹1,016.00 | ₹1,128.12 | 420,533 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-13 | ₹1,117.15 |
| top +7% | 2026-11-13 | ₹1,177.80 |
| 2nd base low | 2026-12-07 | ₹1,030.30 |
| Pivot | 2026-11-13 | ₹1,177.80 |
| Last close | 2026-12-07 | ₹1,034.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-10-15): the left peak is 23.4% under the year's high ₹1,443.00 (2026-07-10) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-10-15): up 48.6% from ₹744.20 (2026-03-30) to ₹1,105.90 (2026-10-15) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 4.6%; the stock's usual weekly range 7.7%); ranges 20.6%, 7.1%, 5.1%, 6.6%, 1.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 1.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13); 1 such down week(s) (2026-11-20) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-11-13 over ₹1,105.90 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +6.5% over that pivot, to ₹1,177.80 on 2026-11-13 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,030.30 is 6.8% under the first base's pivot ₹1,105.90 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 16 sessions (3.2 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-10-15 | Breakout on 2026-11-13 over the pivot ₹1,105.90 on volume +3193.2% vs normal; last close ₹1,034.70, -6.4% from the pivot | no | clear uptrend, flat length, flat depth |
| Double bottom | 2026-05-08 | Breakout on 2026-07-10 over the pivot ₹1,220.00 on volume +573.2% vs normal; last close ₹1,034.70, -15.2% from the pivot | no | clear uptrend, vs market, base length, second bottom |
| Base on top of base | 2026-05-07 | Breakout on 2026-07-10 over the pivot ₹1,260.65 on volume +573.2% vs normal; last close ₹1,034.70, -17.9% from the pivot | no | clear uptrend, market new lows |
| Ascending base | 2026-04-01 | Breakout on 2026-07-10 over the pivot ₹1,226.85 on volume +573.2% vs normal; last close ₹1,034.70, -15.7% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks |
| Cup with handle | 2026-02-19 | Breakout on 2026-05-07 over the pivot ₹1,043.40 on volume +731.3% vs normal; last close ₹1,034.70, -0.8% from the pivot | no | clear uptrend, base length, shakeout |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
