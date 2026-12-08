# TEJASNET — Tejas Networks Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-06-19 over the pivot ₹629.45 on volume +100.0% vs normal; last close ₹411.10, -34.7% from the pivot — since fallen below the base's last low.** Does not qualify — fails clear uptrend, prior uptrend, second length, market new lows.

![weekly chart with the general market](../charts/TEJASNET.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -19.9%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹411.10 | ₹644.75 | ₹294.00 | 36.2% | ₹421.69 | ₹503.58 | 1,792,373 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-06-03 | ₹569.25 |
| top +13% | 2026-06-04 | ₹629.45 |
| 2nd base low | 2026-06-10 | ₹525.60 |
| Pivot | 2026-06-04 | ₹629.45 |
| Breakout | 2026-06-19 | ₹632.35 |
| Last close | 2026-12-07 | ₹411.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2025-09-16): the left peak is 57.1% under the year's high ₹1,459.90 (2024-11-08) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2025-09-16): up 15.5% from ₹542.25 (2025-08-13) to ₹626.20 (2025-09-16) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 4.4%; the stock's usual weekly range 7.3%); ranges 19.3%, 12.9%, 11.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-12) traded 79.0% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-06-05, 2026-06-12); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a saucer with handle broke out on 2026-06-03 over ₹554.95 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +13.4% over that pivot, to ₹629.45 on 2026-06-04 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹525.60 is 5.3% under the first base's pivot ₹554.95 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 11 sessions (2.2 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-06-19 the stock did not close at a 52-week high; the Nifty 500 stood 4.0% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +100.0% against the 50-day average on 2026-06-19 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹632.35, +0.5% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Saucer with handle | 2025-09-16 | Breakout on 2026-06-03 over the pivot ₹554.95 on volume +413.4% vs normal; last close ₹411.10, -25.9% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, saucer shallow, rounded, vs market, upper half, above 10wk, no wedge, handle drop |
| Base on top of base | 2026-05-07 | Breakout on 2026-06-03 over the pivot ₹554.95 on volume +413.4% vs normal; last close ₹411.10, -25.9% from the pivot — since fallen below the base's last low | no | clear uptrend, short advance, second length, market new lows |
| Flat base | 2026-04-10 | Breakout on 2026-05-06 over the pivot ₹461.50 on volume +99.1% vs normal; last close ₹411.10, -10.9% from the pivot | no | clear uptrend, flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
