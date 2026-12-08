# GANDHAR — GANDHAR OIL REFINE IND L

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-10-27 over the pivot ₹313.50 on volume +192.9% vs normal; last close ₹244.55, -22.0% from the pivot — since fallen below the base's last low.** Does not qualify — fails second length, market new lows.

![weekly chart with the general market](../charts/GANDHAR.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,083). It ranks 1,083 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +88.1%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹244.55 | ₹318.90 | ₹115.00 | 23.3% | ₹265.57 | ₹237.03 | 959,142 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-09-30 | ₹278.85 |
| top +12% | 2026-10-12 | ₹311.05 |
| 2nd base low | 2026-10-22 | ₹273.55 |
| Pivot | 2026-10-15 | ₹313.50 |
| Breakout | 2026-10-27 | ₹314.90 |
| Last close | 2026-12-07 | ₹244.55 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-24): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-24): up 163.6% from ₹115.00 (2026-03-30) to ₹303.17 (2026-07-24) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 5.4%; the stock's usual weekly range 9.0%); ranges 9.4%, 9.4%, 31.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 38.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-10-30) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-09-30 over ₹278.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +11.9% over that pivot, to ₹311.05 on 2026-10-12 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹273.55 is 1.6% under the first base's pivot ₹278.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 10 sessions (2.0 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 1 new three-month low(s) during the second base (the last on 2026-10-23) | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-10-27 the stock closed at a 52-week high; the Nifty 500 stood 9.8% under its own | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +192.9% against the 50-day average on 2026-10-27 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹314.90, +0.4% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-07-24 | Breakout on 2026-09-30 over the pivot ₹278.00 on volume -77.7% vs normal; last close ₹244.55, -12.0% from the pivot — since fallen below the base's last low | no | vs market, rounded, base length, upper half, above 10wk, breakout volume |
| Flat base | 2026-05-06 | Breakout on 2026-07-02 over the pivot ₹186.76 on volume -9.5% vs normal; last close ₹244.55, +30.9% from the pivot | no | clear uptrend, flat depth, sideways, breakout volume |
| Double bottom | 2025-06-04 | Breakout on 2026-06-19 over the pivot ₹178.95 on volume +277.1% vs normal; last close ₹244.55, +36.7% from the pivot | no | clear uptrend, vs market, base length, second bottom |
| Ascending base | 2026-03-18 | Breakout on 2026-05-25 over the pivot ₹165.20 on volume +98.4% vs normal; last close ₹244.55, +48.0% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks |
| Cup with handle | 2025-11-13 | Breakout on 2025-12-31 over the pivot ₹152.00 on volume +155.7% vs normal; last close ₹244.55, +60.9% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, shakeout |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
