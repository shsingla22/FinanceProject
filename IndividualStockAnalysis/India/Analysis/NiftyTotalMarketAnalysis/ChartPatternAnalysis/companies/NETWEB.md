# NETWEB — Netweb Technologies India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-04-22 over the pivot ₹3,997.90 on volume +28.3% vs normal; last close ₹4,355.20, +8.9% from the pivot.** Does not qualify — fails clear uptrend, on top, breakout volume.

![weekly chart with the general market](../charts/NETWEB.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +35.3%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹4,355.20 | ₹5,813.00 | ₹2,920.00 | 25.1% | ₹4,307.02 | ₹4,577.57 | 1,332,358 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-02-19 | ₹3,527.90 |
| top +15% | 2026-02-27 | ₹3,994.40 |
| 2nd base low | 2026-03-09 | ₹3,030.10 |
| Pivot | 2026-04-21 | ₹3,997.90 |
| Breakout | 2026-04-22 | ₹4,019.60 |
| Last close | 2026-12-07 | ₹4,355.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-01-19): the left peak is 16.2% under the year's high ₹4,479.00 (2025-10-08) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-01-19): up 199.9% from ₹1,251.55 (2025-04-07) to ₹3,753.00 (2026-01-19) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 6.6%; the stock's usual weekly range 11.0%); ranges 7.5%, 7.5%, 5.8%, 9.9%, 16.7%, 10.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-02) traded 25.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-02-20, 2026-02-27); 1 such down week(s) (2026-03-06) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-02-19 over ₹3,480.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +14.8% over that pivot, to ₹3,994.40 on 2026-02-27 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹3,030.10 is 12.9% under the first base's pivot ₹3,480.00 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 33 sessions (6.6 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-03-30) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-04-22 the stock did not close at a 52-week high; the Nifty 500 stood 4.6% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +28.3% against the 50-day average on 2026-04-22 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹4,019.60, +0.5% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-01-19 | Breakout on 2026-02-27 over the pivot ₹3,751.00 on volume +299.5% vs normal; last close ₹4,355.20, +16.1% from the pivot | no | clear uptrend, vs market, rounded, base length, shakeout, no wedge |
| Double bottom | 2025-10-08 | Breakout on 2026-02-27 over the pivot ₹3,753.00 on volume +299.5% vs normal; last close ₹4,355.20, +16.0% from the pivot | no | vs market, second bottom, middle |
| Flat base | 2025-12-16 | Breakout on 2026-02-27 over the pivot ₹3,753.00 on volume +299.5% vs normal; last close ₹4,355.20, +16.0% from the pivot | no | clear uptrend, flat depth |
| Double bottom | 2026-01-19 | Breakout on 2026-02-19 over the pivot ₹3,480.00 on volume +454.9% vs normal; last close ₹4,355.20, +25.1% from the pivot | no | clear uptrend, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
