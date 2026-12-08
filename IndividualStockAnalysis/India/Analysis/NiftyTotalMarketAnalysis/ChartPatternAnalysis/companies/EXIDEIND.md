# EXIDEIND — Exide Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-07-17 over the pivot ₹431.00 on volume +197.6% vs normal; last close ₹369.25, -14.3% from the pivot — since fallen below the base's last low.** Does not qualify — fails clear uptrend, second length, market new lows.

![weekly chart with the general market](../charts/EXIDEIND.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -2.9%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹369.25 | ₹496.40 | ₹287.00 | 25.6% | ₹372.47 | ₹405.27 | 2,570,551 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-07-02 | ₹419.35 |
| top +3% | 2026-07-02 | ₹422.70 |
| 2nd base low | 2026-07-07 | ₹403.85 |
| Pivot | 2026-07-10 | ₹431.00 |
| Breakout | 2026-07-17 | ₹435.20 |
| Last close | 2026-12-07 | ₹369.25 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-06-04): the left peak is 4.9% under the year's high ₹431.00 (2025-09-10); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-06-04): up 42.8% from ₹287.00 (2026-03-30) to ₹409.80 (2026-06-04) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 2.6%; the stock's usual weekly range 4.3%); ranges 9.4%, 6.4%, 4.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-10) traded 81.2% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-03); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-07-02 over ₹410.50 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +3.0% over that pivot, to ₹422.70 on 2026-07-02 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹403.85 is 1.6% under the first base's pivot ₹410.50 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 11 sessions (2.2 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-07-17 the stock closed at a 52-week high; the Nifty 500 stood 3.2% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +197.6% against the 50-day average on 2026-07-17 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹435.20, +1.0% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-06-02 | Breakout on 2026-07-02 over the pivot ₹410.50 on volume +426.0% vs normal; last close ₹369.25, -10.0% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Base on top of base | 2026-04-29 | Breakout on 2026-05-27 over the pivot ₹379.90 on volume +696.6% vs normal; last close ₹369.25, -2.8% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, second length, market new lows |
| Flat base | 2026-02-04 | Breakout on 2026-04-22 over the pivot ₹345.90 on volume +777.8% vs normal; last close ₹369.25, +6.8% from the pivot | no | clear uptrend, prior uptrend, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
