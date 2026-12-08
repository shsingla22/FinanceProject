# GLAND — Gland Pharma Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-11-09 over the pivot ₹3,208.60 on volume +230.6% vs normal; last close ₹3,452.30, +7.6% from the pivot (the same base also meets the flat base rules).** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/GLAND.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +99.9%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,452.30 | ₹3,533.90 | ₹1,573.60 | 2.3% | ₹3,207.94 | ₹2,795.75 | 449,902 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-10-07 | ₹3,150.60 |
| top +4% | 2026-10-07 | ₹3,171.00 |
| 2nd base low | 2026-10-23 | ₹2,769.80 |
| Pivot | 2026-11-05 | ₹3,208.60 |
| Breakout | 2026-11-09 | ₹3,302.40 |
| Last close | 2026-12-07 | ₹3,452.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-14): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-14): up 93.2% from ₹1,573.60 (2026-03-16) to ₹3,039.80 (2026-08-14) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 3.7%; the stock's usual weekly range 6.2%); ranges 10.1%, 3.4%, 10.8%, 10.5%, 5.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 95.4% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-10-07 over ₹3,042.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +4.2% over that pivot, to ₹3,171.00 on 2026-10-07 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹2,769.80 is 8.9% under the first base's pivot ₹3,042.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 23 sessions (4.6 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 2 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-11-09 the stock closed at a 52-week high; the Nifty 500 stood 2.2% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +230.6% against the 50-day average on 2026-11-09 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹3,302.40, +2.9% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-11 | Breakout on 2026-10-07 over the pivot ₹3,042.00 on volume +59.9% vs normal; last close ₹3,452.30, +13.5% from the pivot (the same base also meets the ascending base and flat base rules) | yes | — |
| Base on top of base | 2026-07-07 | Breakout on 2026-08-10 over the pivot ₹2,634.30 on volume +11.3% vs normal; last close ₹3,452.30, +31.1% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows, breakout volume |
| Base on top of base | 2026-05-21 | Breakout on 2026-06-30 over the pivot ₹2,396.00 on volume +273.4% vs normal; last close ₹3,452.30, +44.1% from the pivot (the same base also meets the ascending base and flat base rules) | no | market new lows |
| Double bottom | 2025-09-29 | Breakout on 2026-05-18 over the pivot ₹1,984.90 on volume +5538.0% vs normal; last close ₹3,452.30, +73.9% from the pivot | no | base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
