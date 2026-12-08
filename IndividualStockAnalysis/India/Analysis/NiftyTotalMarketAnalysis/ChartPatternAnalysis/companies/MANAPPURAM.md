# MANAPPURAM — Manappuram Finance Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-07-21 over the pivot ₹347.90 on volume +237.8% vs normal; last close ₹268.85, -22.7% from the pivot — since fallen below the base's last low.** Does not qualify — fails second length, market new lows.

![weekly chart with the general market](../charts/MANAPPURAM.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -4.8%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹268.85 | ₹381.55 | ₹245.15 | 29.5% | ₹293.94 | ₹320.40 | 6,667,910 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-07-06 | ₹346.10 |
| top +4% | 2026-07-06 | ₹347.90 |
| 2nd base low | 2026-07-17 | ₹318.75 |
| Pivot | 2026-07-06 | ₹347.90 |
| Breakout | 2026-07-21 | ₹351.75 |
| Last close | 2026-12-07 | ₹268.85 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-05-25): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-05-25): up 46.8% from ₹227.55 (2025-05-22) to ₹334.00 (2026-05-25) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 4.0%; the stock's usual weekly range 6.7%); ranges 7.2%, 6.1%, 9.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-17) traded 54.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-24); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-07-06 over ₹335.50 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +3.7% over that pivot, to ₹347.90 on 2026-07-06 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹318.75 is 5.0% under the first base's pivot ₹335.50 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 11 sessions (2.2 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-07-21 the stock closed at a 52-week high; the Nifty 500 stood 3.1% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +237.8% against the 50-day average on 2026-07-21 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹351.75, +1.1% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-05-20 | Breakout on 2026-07-06 over the pivot ₹335.50 on volume +173.2% vs normal; last close ₹268.85, -19.9% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Flat base | 2026-03-19 | Breakout on 2026-04-21 over the pivot ₹274.75 on volume +5.1% vs normal; last close ₹268.85, -2.1% from the pivot | no | clear uptrend, flat length, breakout volume |
| Base on top of base | 2025-09-16 | Breakout on 2025-12-24 over the pivot ₹298.00 on volume +615.4% vs normal; last close ₹268.85, -9.8% from the pivot (the same base also meets the flat base rules) | no | market new lows |
| Base on top of base | 2025-11-26 | Breakout on 2025-12-19 over the pivot ₹292.00 on volume +1.0% vs normal; last close ₹268.85, -7.9% from the pivot | no | second length, market new lows, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
