# PETRONET — Petronet LNG Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-12-04 over the pivot ₹336.30 on volume +63.9% vs normal; last close ₹336.90, +0.2% from the pivot (the same base also meets the flat base rules).** Does not qualify — fails prior uptrend, second length, market new lows.

![weekly chart with the general market](../charts/PETRONET.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +23.9%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹336.90 | ₹345.00 | ₹235.35 | 2.4% | ₹313.23 | ₹292.10 | 3,329,337 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-02 | ₹300.95 |
| top +12% | 2026-11-12 | ₹336.30 |
| 2nd base low | 2026-11-27 | ₹321.30 |
| Pivot | 2026-11-12 | ₹336.30 |
| Breakout | 2026-12-04 | ₹345.00 |
| Last close | 2026-12-07 | ₹336.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-31): the left peak is 7.9% under the year's high ₹326.40 (2026-02-27); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-31): up 27.7% from ₹235.35 (2026-03-23) to ₹300.60 (2026-08-31) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 2.9%; the stock's usual weekly range 4.8%); ranges 7.1%, 2.6%, 2.9%, 5.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 49.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-13); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-11-02 over ₹300.60 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +11.9% over that pivot, to ₹336.30 on 2026-11-12 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹321.30 is 6.9% above the first base's pivot ₹300.60 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 15 sessions (3.0 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-12-04 the stock closed at a 52-week high; the Nifty 500 stood 1.3% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +63.9% against the 50-day average on 2026-12-04 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹345.00, +2.6% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-31 | Breakout on 2026-11-02 over the pivot ₹300.60 on volume +85.0% vs normal; last close ₹336.90, +12.1% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend |
| Base on top of base | 2026-06-17 | Breakout on 2026-08-24 over the pivot ₹294.10 on volume -28.5% vs normal; last close ₹336.90, +14.6% from the pivot (the same base also meets the ascending base and flat base rules) | no | clear uptrend, prior uptrend, market new lows, breakout volume |
| Flat base | 2026-05-05 | Breakout on 2026-06-17 over the pivot ₹291.80 on volume -0.5% vs normal; last close ₹336.90, +15.5% from the pivot | no | clear uptrend, prior uptrend, breakout volume |
| Base on top of base | 2026-02-10 | Breakout on 2026-02-25 over the pivot ₹310.70 on volume +60.3% vs normal; last close ₹336.90, +8.4% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows |
| Base on top of base | 2026-01-06 | Breakout on 2026-02-10 over the pivot ₹302.35 on volume -5.4% vs normal; last close ₹336.90, +11.4% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, breakout volume |
| Base on top of base | 2025-12-04 | Breakout on 2025-12-31 over the pivot ₹284.05 on volume -20.6% vs normal; last close ₹336.90, +18.6% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, second length, market new lows, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
