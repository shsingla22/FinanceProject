# ANANDRATHI — Anand Rathi Wealth Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-11-05 over the pivot ₹2,309.00 on volume +93.4% vs normal; last close ₹2,440.00, +5.7% from the pivot (the same base also meets the flat base rules).** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/ANANDRATHI.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +66.8%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,440.00 | ₹2,478.40 | ₹1,353.85 | 1.6% | ₹2,310.26 | ₹2,130.32 | 426,432 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-08-12 | ₹2,189.00 |
| top +2% | 2026-08-12 | ₹2,222.00 |
| 2nd base low | 2026-09-25 | ₹2,007.00 |
| Pivot | 2026-11-04 | ₹2,309.00 |
| Breakout | 2026-11-05 | ₹2,370.00 |
| Last close | 2026-12-07 | ₹2,440.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-10): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-10): up 114.0% from ₹1,017.05 (2025-07-02) to ₹2,176.20 (2026-07-10) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.3%; the stock's usual weekly range 5.5%); ranges 4.6%, 6.5%, 6.8%, 4.4%, 3.3%, 5.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-25) traded 88.4% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-23); 2 such down week(s) (2026-10-01, 2026-10-09) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-08-12 over ₹2,176.20 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +2.1% over that pivot, to ₹2,222.00 on 2026-08-12 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹2,007.00 is 7.8% under the first base's pivot ₹2,176.20 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 58 sessions (11.6 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-11-05 the stock closed at a 52-week high; the Nifty 500 stood 3.6% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +93.4% against the 50-day average on 2026-11-05 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹2,370.00, +2.6% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-05 | Second base forming for 22 sessions; pivot ₹2,478.40 is 1.6% above the last close ₹2,440.00 | no | market new lows |
| Base on top of base | 2026-07-10 | Breakout on 2026-08-12 over the pivot ₹2,176.20 on volume +21.9% vs normal; last close ₹2,440.00, +12.1% from the pivot (the same base also meets the flat base rules) | no | market new lows, breakout volume |
| Base on top of base | 2026-04-15 | Breakout on 2026-06-22 over the pivot ₹1,887.00 on volume +58.2% vs normal; last close ₹2,440.00, +29.3% from the pivot (the same base also meets the flat base rules) | no | market new lows |
| Base on top of base | 2025-10-14 | Breakout on 2026-04-08 over the pivot ₹1,664.25 on volume +118.2% vs normal; last close ₹2,440.00, +46.6% from the pivot (the same base also meets the flat base rules) | no | on top |
| Cup with handle | 2026-01-13 | Breakout on 2026-04-06 over the pivot ₹1,620.50 on volume +67.9% vs normal; last close ₹2,440.00, +50.6% from the pivot | no | vs market, rounded, base length, upper half, above 10wk |
| Double bottom | 2025-10-14 | Breakout on 2026-04-06 over the pivot ₹1,620.50 on volume +67.9% vs normal; last close ₹2,440.00, +50.6% from the pivot | no | vs market, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
