# KWIL — KWALITY WALL'S (INDIA) L

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-08-20 over the pivot ₹39.45 on volume +594.7% vs normal; last close ₹39.64, +0.5% from the pivot.** Does not qualify — fails market new lows.

![weekly chart with the general market](../charts/KWIL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 592). Its size segment is the Nifty Microcap 250. Over the last year: the stock +34.7%, Nifty 500 +3.3%, Nifty Microcap 250 +15.6%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹39.64 | ₹50.68 | ₹22.24 | 21.8% | ₹39.29 | ₹37.38 | 10,259,181 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-06-04 | ₹35.62 |
| top +20% | 2026-06-12 | ₹37.40 |
| 2nd base low | 2026-07-30 | ₹30.13 |
| Pivot | 2026-06-15 | ₹39.45 |
| Breakout | 2026-08-20 | ₹43.47 |
| Last close | 2026-12-07 | ₹39.64 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-05-07): only 52 sessions of history before the left peak | — n/a |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-05-07): only 52 sessions of history before the left peak | — n/a |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 5.9%; the stock's usual weekly range 9.8%); ranges 6.3%, 10.4%, 7.6%, 12.8%, 9.7%, 28.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-31) traded 29.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-06-05, 2026-06-12, 2026-08-21); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-06-04 over ₹31.19 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +19.9% over that pivot, to ₹37.40 on 2026-06-12 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹30.13 is 3.4% under the first base's pivot ₹31.19 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 48 sessions (9.6 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-08-20 the stock closed at a 52-week high; the Nifty 500 stood 2.4% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +594.7% against the 50-day average on 2026-08-20 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹43.47, +10.2% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-05-07 | Breakout on 2026-06-04 over the pivot ₹31.19 on volume +839.3% vs normal; last close ₹39.64, +27.1% from the pivot | no | flat length, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
