# AGIIL — AGI INFRA LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-04-08 over the pivot ₹322.40 on volume +279.6% vs normal; last close ₹344.85, +7.0% from the pivot.** Does not qualify — fails short advance.

![weekly chart with the general market](../charts/AGIIL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 982). It ranks 982 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +27.3%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹344.85 | ₹434.40 | ₹197.95 | 20.6% | ₹286.45 | ₹310.09 | 1,873,829 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2025-09-24 | ₹247.52 |
| top +23% | 2025-10-10 | ₹298.80 |
| 2nd base low | 2025-10-15 | ₹224.70 |
| Pivot | 2026-03-20 | ₹322.40 |
| Breakout | 2026-04-08 | ₹339.75 |
| Last close | 2026-12-07 | ₹344.85 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2025-08-18): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2025-08-18): up 199.0% from ₹80.60 (2024-08-14) to ₹241.00 (2025-08-18) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 5.8%; the stock's usual weekly range 9.7%); ranges 10.0%, 10.6%, 10.1%, 9.5%, 11.2%, 24.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-02-06) traded 30.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 8 up week(s) on volume ≥ 1.5x the 10-week average (2026-02-20, 2026-02-27, 2026-03-20, 2026-04-10); 2 such down week(s) (2025-10-17, 2026-02-01) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2025-09-24 over ₹242.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +23.5% over that pivot, to ₹298.80 on 2025-10-10 | ❌ **fail** |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹224.70 is 7.1% under the first base's pivot ₹242.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 120 sessions (24.0 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 13 new three-month low(s) during the second base (the last on 2026-03-30) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-04-08 the stock closed at a 52-week high; the Nifty 500 stood 8.1% under its own | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +279.6% against the 50-day average on 2026-04-08 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹339.75, +5.4% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2025-11-20 | Breakout on 2026-01-07 over the pivot ₹286.00 on volume +1751.6% vs normal; last close ₹344.85, +20.6% from the pivot | no | vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
