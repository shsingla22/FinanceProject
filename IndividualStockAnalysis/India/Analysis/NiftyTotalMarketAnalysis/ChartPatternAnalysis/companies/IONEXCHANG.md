# IONEXCHANG — Ion Exchange (India) Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-05-05 over the pivot ₹414.50 on volume +230.1% vs normal; last close ₹259.40, -37.4% from the pivot — since fallen below the base's last low.** Does not qualify — fails clear uptrend, prior uptrend, second length, market new lows.

![weekly chart with the general market](../charts/IONEXCHANG.png)

**The market around it.** It ranks 757 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -25.9%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹259.40 | ₹486.00 | ₹252.55 | 46.6% | ₹316.41 | ₹372.09 | 393,397 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-04-15 | ₹400.05 |
| top +3% | 2026-04-15 | ₹406.80 |
| 2nd base low | 2026-04-21 | ₹389.10 |
| Pivot | 2026-04-23 | ₹414.50 |
| Breakout | 2026-05-05 | ₹421.25 |
| Last close | 2026-12-07 | ₹259.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-02-11): the left peak is 30.4% under the year's high ₹580.75 (2025-07-17) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-02-11): up 25.4% from ₹322.10 (2026-01-30) to ₹404.00 (2026-02-11) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 4.0%; the stock's usual weekly range 6.7%); ranges 12.7%, 6.4%, 5.0%, 8.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-24) traded 98.4% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-05-08); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-04-15 over ₹393.70 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +3.3% over that pivot, to ₹406.80 on 2026-04-15 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹389.10 is 1.2% under the first base's pivot ₹393.70 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 13 sessions (2.6 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-05-05 the stock did not close at a 52-week high; the Nifty 500 stood 5.4% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +230.1% against the 50-day average on 2026-05-05 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹421.25, +1.6% over the pivot, in the lower half of the day's range | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2025-12-16 | Breakout on 2026-04-21 over the pivot ₹404.00 on volume +21.5% vs normal; last close ₹259.40, -35.8% from the pivot | no | clear uptrend, prior uptrend, breakout volume |
| Double bottom | 2026-02-11 | Breakout on 2026-04-15 over the pivot ₹393.70 on volume +15.5% vs normal; last close ₹259.40, -34.1% from the pivot | no | clear uptrend, prior uptrend, base length, second bottom, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
