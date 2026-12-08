# ABSLAMC — Aditya Birla Sun Life AMC Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-06-15 over the pivot ₹1,123.50 on volume +110.3% vs normal; last close ₹897.90, -20.1% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules).** Does not qualify — fails market new lows.

![weekly chart with the general market](../charts/ABSLAMC.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +22.1%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹897.90 | ₹1,224.90 | ₹710.30 | 26.7% | ₹918.89 | ₹1,019.08 | 227,769 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-04-15 | ₹1,047.75 |
| top +3% | 2026-04-17 | ₹1,073.95 |
| 2nd base low | 2026-05-18 | ₹979.10 |
| Pivot | 2026-05-07 | ₹1,123.50 |
| Breakout | 2026-06-15 | ₹1,146.10 |
| Last close | 2026-12-07 | ₹897.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-03-10): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-03-10): up 88.1% from ₹556.45 (2025-04-07) to ₹1,046.55 (2026-03-10) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.0%; the stock's usual weekly range 6.6%); ranges 11.8%, 5.6%, 6.2%, 8.7%, 5.6%, 8.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-05-22) traded 48.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-04-24) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-04-15 over ₹1,046.55 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +2.6% over that pivot, to ₹1,073.95 on 2026-04-17 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹979.10 is 6.4% under the first base's pivot ₹1,046.55 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 39 sessions (7.8 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-06-15 the stock closed at a 52-week high; the Nifty 500 stood 5.0% under its own | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +110.3% against the 50-day average on 2026-06-15 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,146.10, +2.0% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-05-07 | Breakout on 2026-06-10 over the pivot ₹1,089.50 on volume +41.0% vs normal; last close ₹897.90, -17.6% from the pivot — since fallen below the base's last low | no | vs market, rounded, base length, upper half, above 10wk, no wedge |
| Flat base | 2026-03-10 | Breakout on 2026-04-15 over the pivot ₹1,046.55 on volume +2.4% vs normal; last close ₹897.90, -14.2% from the pivot | no | flat length, flat depth, breakout volume |
| Base on top of base | 2026-02-18 | Breakout on 2026-03-10 over the pivot ₹934.60 on volume +1306.6% vs normal; last close ₹897.90, -3.9% from the pivot | no | second length |
| Double bottom | 2025-08-20 | Breakout on 2026-02-18 over the pivot ₹884.25 on volume +118.0% vs normal; last close ₹897.90, +1.5% from the pivot | no | vs market, second bottom |
| Flat base | 2026-01-06 | Breakout on 2026-02-12 over the pivot ₹870.90 on volume +72.8% vs normal; last close ₹897.90, +3.1% from the pivot | no | flat depth |
| Double bottom | 2026-01-06 | Breakout on 2026-02-11 over the pivot ₹850.50 on volume +104.8% vs normal; last close ₹897.90, +5.6% from the pivot | no | vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
