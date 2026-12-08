# USHAMART — Usha Martin Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-09-21 over the pivot ₹529.30 on volume +390.9% vs normal; last close ₹449.35, -15.1% from the pivot — since fallen below the base's last low (the same base also meets the ascending base and flat base rules).** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/USHAMART.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +6.3%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹449.35 | ₹542.60 | ₹380.00 | 17.2% | ₹468.95 | ₹487.46 | 472,742 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-07-03 | ₹514.10 |
| top +2% | 2026-07-03 | ₹517.50 |
| 2nd base low | 2026-09-16 | ₹464.15 |
| Pivot | 2026-09-04 | ₹529.30 |
| Breakout | 2026-09-21 | ₹533.90 |
| Last close | 2026-12-07 | ₹449.35 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-06-04): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-06-04): up 74.5% from ₹302.30 (2025-06-16) to ₹527.50 (2026-06-04) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.3%; the stock's usual weekly range 7.2%); ranges 7.8%, 6.1%, 4.0%, 8.5%, 5.7%, 9.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-03) traded 119.6% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-31, 2026-09-04); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-07-03 over ₹505.40 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +2.4% over that pivot, to ₹517.50 on 2026-07-03 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹464.15 is 8.2% under the first base's pivot ₹505.40 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 55 sessions (11.0 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 2 new three-month low(s) during the second base (the last on 2026-09-15) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-09-21 the stock closed at a 52-week high; the Nifty 500 stood 5.1% under its own | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +390.9% against the 50-day average on 2026-09-21 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹533.90, +0.9% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-21 | Right side of the W forming for 53 sessions; pivot ₹495.60 is 10.3% above the last close ₹449.35 | no | vs market, base length |
| Double bottom | 2026-11-12 | Right side of the W forming for 17 sessions; pivot ₹475.90 is 5.9% above the last close ₹449.35 | no | depth, vs market, base length |
| Flat base | 2026-09-21 | Flat base forming for 53 sessions; pivot ₹542.60 is 20.8% above the last close ₹449.35 | no | flat depth, sideways |
| Double bottom | 2026-06-04 | Breakout on 2026-07-03 over the pivot ₹505.40 on volume +6.9% vs normal; last close ₹449.35, -11.1% from the pivot | no | vs market, base length, breakout volume |
| Base on top of base | 2026-04-16 | Breakout on 2026-05-27 over the pivot ₹490.00 on volume +842.7% vs normal; last close ₹449.35, -8.3% from the pivot (the same base also meets the base on top of base rules) | no | market new lows |
| Double bottom | 2025-11-10 | Breakout on 2026-05-07 over the pivot ₹470.00 on volume +2.9% vs normal; last close ₹449.35, -4.4% from the pivot | no | vs market, second bottom, breakout volume |
| Ascending base | 2026-02-10 | Breakout on 2026-04-16 over the pivot ₹443.25 on volume -52.1% vs normal; last close ₹449.35, +1.4% from the pivot | no | clear uptrend, higher lows, market pullbacks, breakout volume |
| Double bottom | 2026-01-06 | Breakout on 2026-04-09 over the pivot ₹430.40 on volume -38.3% vs normal; last close ₹449.35, +4.4% from the pivot | no | vs market, upper half, above 10wk, breakout volume |
| Double bottom | 2026-02-10 | Breakout on 2026-04-09 over the pivot ₹430.40 on volume -38.3% vs normal; last close ₹449.35, +4.4% from the pivot | no | clear uptrend, vs market, base length, second bottom, upper half, above 10wk, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
