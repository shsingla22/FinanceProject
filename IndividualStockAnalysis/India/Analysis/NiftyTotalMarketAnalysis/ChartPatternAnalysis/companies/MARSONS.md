# MARSONS — MARSONS LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-12-03 over the pivot ₹172.78 on volume +367.4% vs normal; last close ₹175.46, +1.6% from the pivot.** Does not qualify — fails clear uptrend, market new lows.

![weekly chart with the general market](../charts/MARSONS.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,161). It ranks 1,161 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +26.6%, Nifty 500 +13.3%, Nifty Microcap 250 +27.5%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹175.46 | ₹184.70 | ₹100.25 | 5.0% | ₹147.92 | ₹130.22 | 6,272,679 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-10-30 | ₹148.62 |
| top +19% | 2026-11-02 | ₹165.98 |
| 2nd base low | 2026-11-13 | ₹142.86 |
| Pivot | 2026-11-16 | ₹172.78 |
| Breakout | 2026-12-03 | ₹173.36 |
| Last close | 2026-12-07 | ₹175.46 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-09-07): the left peak is 17.7% under the year's high ₹175.40 (2026-05-07) — a lower high: the stock was not rising into the base | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-09-07): up 43.9% from ₹100.25 (2026-08-12) to ₹144.28 (2026-09-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 6.8%; the stock's usual weekly range 11.4%); ranges 11.2%, 11.8%, 16.2%, 10.3%, 20.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 33.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30, 2026-11-08, 2026-11-20, 2026-12-04); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-10-30 over ₹138.95 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +19.5% over that pivot, to ₹165.98 on 2026-11-02 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹142.86 is 2.8% above the first base's pivot ₹138.95 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 22 sessions (4.4 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-12-03 the stock closed at a 52-week high; the Nifty 500 stood 1.4% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +367.4% against the 50-day average on 2026-12-03 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹173.36, +0.3% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-07 | Breakout on 2026-10-30 over the pivot ₹138.95 on volume +725.2% vs normal; last close ₹175.46, +26.3% from the pivot | no | clear uptrend, vs market, base length, second bottom, upper half, above 10wk, handle drop |
| Flat base | 2026-10-07 | Breakout on 2026-10-30 over the pivot ₹138.95 on volume +725.2% vs normal; last close ₹175.46, +26.3% from the pivot | no | clear uptrend, flat length, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
