# VRLLOG — VRL LOGISTICS LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-11-04 over the pivot ₹319.20 on volume +825.8% vs normal; last close ₹336.40, +5.4% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend.

![weekly chart with the general market](../charts/VRLLOG.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 822). It ranks 822 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +23.4%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹336.40 | ₹350.30 | ₹225.00 | 4.0% | ₹307.02 | ₹277.11 | 1,143,102 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-08-03 | ₹272.10 |
| top +15% | 2026-08-11 | ₹310.00 |
| 2nd base low | 2026-10-23 | ₹247.55 |
| Pivot | 2026-11-03 | ₹319.20 |
| Breakout | 2026-11-04 | ₹331.20 |
| Last close | 2026-12-07 | ₹336.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-04-15): the left peak is 13.7% under the year's high ₹324.50 (2025-07-17) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-04-15): up 24.4% from ₹225.00 (2026-04-02) to ₹280.00 (2026-04-15) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 3.0%, 2.4%, 6.5%, 15.9%, 7.3%, 27.7% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 20.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-07, 2026-08-14, 2026-11-08); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-08-03 over ₹270.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +14.8% over that pivot, to ₹310.00 on 2026-08-11 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹247.55 is 8.3% under the first base's pivot ₹270.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 58 sessions (11.6 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-11-04 the stock closed at a 52-week high; the Nifty 500 stood 5.5% under its own | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +825.8% against the 50-day average on 2026-11-04 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹331.20, +3.8% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-02-10 | Breakout on 2026-08-04 over the pivot ₹280.00 on volume +1731.6% vs normal; last close ₹336.40, +20.1% from the pivot | no | clear uptrend, second bottom |
| Flat base | 2026-04-15 | Breakout on 2026-08-04 over the pivot ₹280.00 on volume +1731.6% vs normal; last close ₹336.40, +20.1% from the pivot | no | clear uptrend, prior uptrend, flat depth |
| Double bottom | 2026-04-15 | Breakout on 2026-08-03 over the pivot ₹270.00 on volume +242.2% vs normal; last close ₹336.40, +24.6% from the pivot | no | clear uptrend, prior uptrend, vs market, second bottom |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
