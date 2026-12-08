# ETERNAL — Eternal Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-11-03 over the pivot ₹348.35 on volume -32.8% vs normal; last close ₹379.00, +8.8% from the pivot (the same base also meets the flat base rules).** Does not qualify — fails breakout volume.

![weekly chart with the general market](../charts/ETERNAL.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +25.7%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹379.00 | ₹382.00 | ₹212.60 | 0.8% | ₹351.53 | ₹312.65 | 25,261,075 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-09-21 | ₹335.90 |
| top +3% | 2026-09-23 | ₹344.40 |
| 2nd base low | 2026-10-23 | ₹301.75 |
| Pivot | 2026-11-02 | ₹348.35 |
| Breakout | 2026-11-03 | ₹349.45 |
| Last close | 2026-12-07 | ₹379.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2025-10-16): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2025-10-16): up 89.1% from ₹194.80 (2025-04-07) to ₹368.45 (2025-10-16) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.0%; the stock's usual weekly range 6.7%); ranges 8.1%, 7.6%, 4.6%, 8.0%, 9.6%, 7.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-01) traded 88.1% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a saucer with handle broke out on 2026-09-21 over ₹332.95 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +3.4% over that pivot, to ₹344.40 on 2026-09-23 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹301.75 is 9.4% under the first base's pivot ₹332.95 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 27 sessions (5.4 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 6 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-11-03 the stock closed at a 52-week high; the Nifty 500 stood 6.6% under its own | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | -32.8% against the 50-day average on 2026-11-03 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹349.45, +0.3% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-23 | Breakout on 2026-10-29 over the pivot ₹332.70 on volume +2.1% vs normal; last close ₹379.00, +13.9% from the pivot | no | base length, breakout volume |
| Saucer with handle | 2025-10-16 | Breakout on 2026-09-21 over the pivot ₹332.95 on volume -35.3% vs normal; last close ₹379.00, +13.8% from the pivot | no | saucer shallow, vs market, above 10wk, breakout volume |
| Base on top of base | 2026-07-29 | Breakout on 2026-08-20 over the pivot ₹325.00 on volume +13.6% vs normal; last close ₹379.00, +16.6% from the pivot | no | clear uptrend, second length, market new lows, breakout volume |
| Cup with handle | 2026-02-10 | Breakout on 2026-07-28 over the pivot ₹300.35 on volume +115.0% vs normal; last close ₹379.00, +26.2% from the pivot | no | clear uptrend, vs market |
| Base on top of base | 2026-07-07 | Breakout on 2026-07-28 over the pivot ₹300.35 on volume +115.0% vs normal; last close ₹379.00, +26.2% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows |
| Flat base | 2026-04-29 | Breakout on 2026-07-01 over the pivot ₹267.50 on volume +103.6% vs normal; last close ₹379.00, +41.7% from the pivot | no | clear uptrend, prior uptrend |
| Ascending base | 2026-03-25 | Breakout on 2026-07-01 over the pivot ₹265.40 on volume +103.6% vs normal; last close ₹379.00, +42.8% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks |
| Double bottom | 2026-04-29 | Breakout on 2026-06-19 over the pivot ₹260.52 on volume -23.6% vs normal; last close ₹379.00, +45.5% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, base length, breakout volume |
| Base on top of base | 2026-05-27 | Breakout on 2026-06-19 over the pivot ₹262.50 on volume -23.6% vs normal; last close ₹379.00, +44.4% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, breakout volume |
| Cup with handle | 2026-04-29 | Breakout on 2026-05-26 over the pivot ₹249.85 on volume -48.2% vs normal; last close ₹379.00, +51.7% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
