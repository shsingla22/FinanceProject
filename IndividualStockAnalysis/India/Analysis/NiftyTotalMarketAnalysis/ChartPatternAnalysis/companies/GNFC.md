# GNFC — Gujarat Narmada Valley Fertilizers and Chemicals Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-09-23 over the pivot ₹619.00 on volume +150.2% vs normal; last close ₹442.35, -28.5% from the pivot — since fallen below the base's last low (the same base also meets the base on top of base and flat base rules).** Does not qualify — fails clear uptrend.

![weekly chart with the general market](../charts/GNFC.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -11.9%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹442.35 | ₹636.00 | ₹365.00 | 30.4% | ₹489.26 | ₹526.80 | 555,857 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-06-17 | ₹559.25 |
| top +14% | 2026-06-22 | ₹616.00 |
| 2nd base low | 2026-07-24 | ₹492.10 |
| Pivot | 2026-08-18 | ₹619.00 |
| Breakout | 2026-09-23 | ₹623.05 |
| Last close | 2026-12-07 | ₹442.35 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-05-19): the left peak is 3.8% under the year's high ₹573.75 (2025-07-02); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-05-19): up 51.2% from ₹365.00 (2026-03-30) to ₹552.00 (2026-05-19) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.0%; the stock's usual weekly range 5.0%); ranges 8.4%, 5.3%, 4.8%, 8.7%, 11.9%, 8.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-24) traded 35.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 5 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-07, 2026-08-21, 2026-09-18, 2026-09-25); 1 such down week(s) (2026-09-11) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-06-17 over ₹539.60 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +14.2% over that pivot, to ₹616.00 on 2026-06-22 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹492.10 is 8.8% under the first base's pivot ₹539.60 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 65 sessions (13.0 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 2 new three-month low(s) during the second base (the last on 2026-09-15) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-09-23 the stock closed at a 52-week high; the Nifty 500 stood 4.8% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +150.2% against the 50-day average on 2026-09-23 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹623.05, +0.7% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Ascending base | 2026-03-12 | Breakout on 2026-09-23 over the pivot ₹616.00 on volume +150.2% vs normal; last close ₹442.35, -28.2% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks |
| Cup with handle | 2026-06-22 | Breakout on 2026-08-14 over the pivot ₹561.95 on volume +93.1% vs normal; last close ₹442.35, -21.3% from the pivot — since fallen below the base's last low | no | vs market, base length, shakeout, upper half, no wedge |
| Double bottom | 2026-05-19 | Breakout on 2026-06-17 over the pivot ₹539.60 on volume +190.1% vs normal; last close ₹442.35, -18.0% from the pivot | no | clear uptrend, vs market, base length, second bottom |
| Base on top of base | 2026-05-19 | Breakout on 2026-06-17 over the pivot ₹552.00 on volume +190.1% vs normal; last close ₹442.35, -19.9% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows |
| Cup with handle | 2026-02-10 | Breakout on 2026-05-06 over the pivot ₹496.80 on volume +246.4% vs normal; last close ₹442.35, -11.0% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, rounded, shakeout |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
