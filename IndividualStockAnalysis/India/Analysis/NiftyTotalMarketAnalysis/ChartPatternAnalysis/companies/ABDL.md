# ABDL — Allied Blenders and Distillers Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-11-16 over the pivot ₹768.00 on volume -15.5% vs normal; last close ₹859.50, +11.9% from the pivot (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, breakout volume.

![weekly chart with the general market](../charts/ABDL.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +38.0%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹859.50 | ₹916.75 | ₹382.10 | 6.2% | ₹766.58 | ₹669.60 | 1,003,522 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-09-21 | ₹656.30 |
| top +10% | 2026-09-24 | ₹722.00 |
| 2nd base low | 2026-10-28 | ₹654.00 |
| Pivot | 2026-11-12 | ₹768.00 |
| Breakout | 2026-11-16 | ₹784.25 |
| Last close | 2026-12-07 | ₹859.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-06): the left peak is the year's high; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-06): up 86.3% from ₹382.10 (2026-03-23) to ₹711.70 (2026-07-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.9%; the stock's usual weekly range 8.1%); ranges 6.7%, 9.8%, 13.0%, 9.1%, 7.4%, 9.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 42.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-25); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-09-21 over ₹655.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +10.2% over that pivot, to ₹722.00 on 2026-09-24 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹654.00 is 0.2% under the first base's pivot ₹655.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 35 sessions (7.0 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 6 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-11-16 the stock closed at a 52-week high; the Nifty 500 stood 1.4% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | -15.5% against the 50-day average on 2026-11-16 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹784.25, +2.1% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-10-15 | Breakout on 2026-11-11 over the pivot ₹728.40 on volume -53.2% vs normal; last close ₹859.50, +18.0% from the pivot | no | vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume |
| Flat base | 2026-07-06 | Breakout on 2026-09-24 over the pivot ₹711.70 on volume +989.1% vs normal; last close ₹859.50, +20.8% from the pivot | no | clear uptrend, flat depth |
| Double bottom | 2026-07-06 | Breakout on 2026-09-21 over the pivot ₹655.00 on volume +5.0% vs normal; last close ₹859.50, +31.2% from the pivot | no | clear uptrend, vs market, base length, breakout volume |
| Base on top of base | 2026-06-12 | Breakout on 2026-06-29 over the pivot ₹652.60 on volume +321.5% vs normal; last close ₹859.50, +31.7% from the pivot | no | second length, market new lows |
| Saucer with handle | 2025-11-28 | Breakout on 2026-06-11 over the pivot ₹600.00 on volume +196.7% vs normal; last close ₹859.50, +43.3% from the pivot | no | saucer shallow, rounded, vs market, upper half, above 10wk, no wedge, handle drop |
| Flat base | 2026-05-08 | Breakout on 2026-06-11 over the pivot ₹600.00 on volume +196.7% vs normal; last close ₹859.50, +43.3% from the pivot | no | clear uptrend, flat length, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
