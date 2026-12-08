# ELGIEQUIP — Elgi Equipments Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-08-19 over the pivot ₹633.85 on volume +222.4% vs normal; last close ₹562.00, -11.3% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, market new lows.

![weekly chart with the general market](../charts/ELGIEQUIP.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +12.4%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹562.00 | ₹653.40 | ₹408.25 | 14.0% | ₹556.91 | ₹584.51 | 344,626 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-05-27 | ₹577.90 |
| top +2% | 2026-05-27 | ₹589.00 |
| 2nd base low | 2026-07-14 | ₹565.40 |
| Pivot | 2026-05-29 | ₹633.85 |
| Breakout | 2026-08-19 | ₹637.80 |
| Last close | 2026-12-07 | ₹562.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-02-23): the left peak is 9.2% under the year's high ₹608.40 (2025-07-24); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-02-23): up 37.8% from ₹401.00 (2025-04-09) to ₹552.50 (2026-02-23) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 4.2%; the stock's usual weekly range 7.0%); ranges 3.4%, 6.7%, 3.3%, 5.1%, 8.1%, 6.4% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-31) traded 20.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-05-29, 2026-06-05, 2026-08-14, 2026-08-21); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-05-27 over ₹574.95 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +2.4% over that pivot, to ₹589.00 on 2026-05-27 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹565.40 is 1.7% under the first base's pivot ₹574.95 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 58 sessions (11.6 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-08-19 the stock closed at a 52-week high; the Nifty 500 stood 3.0% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +222.4% against the 50-day average on 2026-08-19 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹637.80, +0.6% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-05-29 | Breakout on 2026-08-14 over the pivot ₹607.00 on volume +1297.9% vs normal; last close ₹562.00, -7.4% from the pivot — since fallen below the base's last low | no | depth, vs market, base length, upper half, above 10wk |
| Base on top of base | 2026-02-23 | Breakout on 2026-05-27 over the pivot ₹574.95 on volume +161.1% vs normal; last close ₹562.00, -2.3% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, on top |
| Ascending base | 2025-11-28 | Breakout on 2026-04-22 over the pivot ₹552.50 on volume +79.1% vs normal; last close ₹562.00, +1.7% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, higher lows, market pullbacks |
| Double bottom | 2025-07-24 | Breakout on 2026-02-18 over the pivot ₹534.40 on volume +203.4% vs normal; last close ₹562.00, +5.2% from the pivot | no | clear uptrend, vs market, base length |
| Double bottom | 2025-11-17 | Breakout on 2026-02-18 over the pivot ₹520.80 on volume +203.4% vs normal; last close ₹562.00, +7.9% from the pivot | no | clear uptrend, vs market, second bottom |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
