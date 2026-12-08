# MAHSEAMLES — Maharashtra Seamless Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-09-10 over the pivot ₹717.80 on volume +513.5% vs normal; last close ₹486.80, -32.2% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, prior uptrend, market new lows.

![weekly chart with the general market](../charts/MAHSEAMLES.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -17.4%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹486.80 | ₹768.00 | ₹447.10 | 36.6% | ₹531.98 | ₹601.65 | 476,129 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-04-07 | ₹603.95 |
| top +11% | 2026-04-22 | ₹669.40 |
| 2nd base low | 2026-07-24 | ₹557.20 |
| Pivot | 2026-09-07 | ₹717.80 |
| Breakout | 2026-09-10 | ₹718.95 |
| Last close | 2026-12-07 | ₹486.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2025-12-01): the left peak is 26.4% under the year's high ₹814.30 (2024-12-11) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2025-12-01): up 10.8% from ₹540.50 (2025-11-06) to ₹599.00 (2025-12-01) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.7%; the stock's usual weekly range 6.2%); ranges 5.4%, 6.3%, 8.3%, 5.4%, 7.5%, 9.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-17) traded 30.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-21, 2026-08-28, 2026-09-04, 2026-09-11); 1 such down week(s) (2026-07-03) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-04-07 over ₹601.55 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +11.3% over that pivot, to ₹669.40 on 2026-04-22 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹557.20 is 7.4% under the first base's pivot ₹601.55 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 98 sessions (19.6 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-09-10 the stock closed at a 52-week high; the Nifty 500 stood 4.8% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +513.5% against the 50-day average on 2026-09-10 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹718.95, +0.2% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-06-23 | Breakout on 2026-08-28 over the pivot ₹658.90 on volume +213.7% vs normal; last close ₹486.80, -26.1% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, shakeout, no wedge |
| Double bottom | 2026-04-23 | Breakout on 2026-08-28 over the pivot ₹661.50 on volume +213.7% vs normal; last close ₹486.80, -26.4% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, second bottom, handle length, upper half, above 10wk, no wedge, handle drop |
| Flat base | 2025-12-01 | Breakout on 2026-04-07 over the pivot ₹601.55 on volume +9.2% vs normal; last close ₹486.80, -19.1% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat depth, breakout volume |
| Base on top of base | 2026-02-26 | Breakout on 2026-03-25 over the pivot ₹577.85 on volume +99.5% vs normal; last close ₹486.80, -15.8% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, second length |
| Cup with handle | 2025-12-01 | Breakout on 2026-02-26 over the pivot ₹552.50 on volume +483.3% vs normal; last close ₹486.80, -11.9% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, rounded, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
