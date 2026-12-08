# TALBROAUTO — TALBROS AUTO. COMP. LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-09-18 over the pivot ₹451.60 on volume +822.0% vs normal; last close ₹411.95, -8.8% from the pivot (the same base also meets the flat base rules).** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/TALBROAUTO.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,038). It ranks 1,038 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +42.7%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹411.95 | ₹485.80 | ₹219.90 | 15.2% | ₹387.57 | ₹398.04 | 434,661 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-08-05 | ₹438.30 |
| top +4% | 2026-08-05 | ₹442.00 |
| 2nd base low | 2026-08-31 | ₹394.50 |
| Pivot | 2026-08-10 | ₹451.60 |
| Breakout | 2026-09-18 | ₹476.70 |
| Last close | 2026-12-07 | ₹411.95 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-02): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-02): up 97.8% from ₹219.90 (2026-03-24) to ₹435.00 (2026-07-02) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.9%; the stock's usual weekly range 8.1%); ranges 11.5%, 6.8%, 6.4%, 5.8%, 7.1%, 14.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-04) traded 32.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-11, 2026-09-18); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-08-05 over ₹425.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +4.0% over that pivot, to ₹442.00 on 2026-08-05 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹394.50 is 7.2% under the first base's pivot ₹425.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 31 sessions (6.2 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 2 new three-month low(s) during the second base (the last on 2026-09-15) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-09-18 the stock closed at a 52-week high; the Nifty 500 stood 5.2% under its own | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +822.0% against the 50-day average on 2026-09-18 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹476.70, +5.6% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-09-21 | Handle forming for 18 sessions; pivot ₹457.00 is 10.9% above the last close ₹411.95 | no | vs market, rounded, base length, upper half, above 10wk, handle drop |
| Flat base | 2026-11-11 | Flat base forming for 18 sessions; pivot ₹457.00 is 10.9% above the last close ₹411.95 | no | flat length, flat depth |
| Double bottom | 2026-07-02 | Breakout on 2026-08-05 over the pivot ₹425.00 on volume +81.8% vs normal; last close ₹411.95, -3.1% from the pivot | no | vs market, base length |
| Base on top of base | 2026-06-25 | Breakout on 2026-08-05 over the pivot ₹435.00 on volume +81.8% vs normal; last close ₹411.95, -5.3% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Base on top of base | 2026-04-29 | Breakout on 2026-06-24 over the pivot ₹385.85 on volume +269.2% vs normal; last close ₹411.95, +6.8% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Double bottom | 2025-12-16 | Breakout on 2026-04-27 over the pivot ₹294.90 on volume +233.4% vs normal; last close ₹411.95, +39.7% from the pivot | no | clear uptrend, vs market |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
