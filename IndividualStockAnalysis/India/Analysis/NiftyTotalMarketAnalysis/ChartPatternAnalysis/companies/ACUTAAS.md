# ACUTAAS — Acutaas Chemicals Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-12-03 over the pivot ₹4,165.50 on volume -10.0% vs normal; last close ₹4,337.00, +4.1% from the pivot.** Does not qualify — fails market new lows, breakout volume.

![weekly chart with the general market](../charts/ACUTAAS.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +144.5%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹4,337.00 | ₹4,359.00 | ₹1,570.00 | 0.5% | ₹3,789.93 | ₹3,450.93 | 648,247 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-10-27 | ₹3,793.30 |
| top +15% | 2026-10-29 | ₹4,032.20 |
| 2nd base low | 2026-11-06 | ₹3,704.90 |
| Pivot | 2026-11-30 | ₹4,165.50 |
| Breakout | 2026-12-03 | ₹4,190.00 |
| Last close | 2026-12-07 | ₹4,337.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-06): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-06): up 253.2% from ₹1,059.00 (2025-06-26) to ₹3,740.00 (2026-07-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.9%; the stock's usual weekly range 8.1%); ranges 22.4%, 8.7%, 8.6%, 8.6%, 10.2%, 5.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 48.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-10-27 over ₹3,509.90 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +14.9% over that pivot, to ₹4,032.20 on 2026-10-29 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹3,704.90 is 5.6% above the first base's pivot ₹3,509.90 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 24 sessions (4.8 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-12-03 the stock closed at a 52-week high; the Nifty 500 stood 1.4% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | -10.0% against the 50-day average on 2026-12-03 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹4,190.00, +0.6% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-07-06 | Breakout on 2026-10-27 over the pivot ₹3,509.90 on volume +1254.2% vs normal; last close ₹4,337.00, +23.6% from the pivot | no | vs market |
| Double bottom | 2026-09-21 | Breakout on 2026-10-27 over the pivot ₹3,366.60 on volume +1254.2% vs normal; last close ₹4,337.00, +28.8% from the pivot | no | base length, second bottom |
| Flat base | 2026-07-06 | Breakout on 2026-10-27 over the pivot ₹3,740.00 on volume +1254.2% vs normal; last close ₹4,337.00, +16.0% from the pivot | no | flat depth |
| Base on top of base | 2026-02-03 | Breakout on 2026-02-18 over the pivot ₹2,120.00 on volume +54.1% vs normal; last close ₹4,337.00, +104.6% from the pivot | no | second length, market new lows |
| Flat base | 2025-11-24 | Breakout on 2026-01-29 over the pivot ₹1,902.00 on volume +302.5% vs normal; last close ₹4,337.00, +128.0% from the pivot | no | flat depth |
| Double bottom | 2025-11-24 | Breakout on 2026-01-28 over the pivot ₹1,807.80 on volume +332.9% vs normal; last close ₹4,337.00, +139.9% from the pivot | no | vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
