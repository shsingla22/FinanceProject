# CMPDI — CENTRAL MINE P N D INST L

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-07-03 over the pivot ₹273.70 on volume +53.4% vs normal; last close ₹203.96, -25.5% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules).** Does not qualify — fails second length, market new lows.

![weekly chart with the general market](../charts/CMPDI.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 457). Its size segment is the Nifty Smallcap 250. Over the last year: the stock +32.4%, Nifty 500 +18.1%, Nifty Smallcap 250 +26.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹203.96 | ₹283.69 | ₹150.16 | 28.1% | ₹192.10 | ₹223.20 | 1,775,178 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-06-16 | ₹258.51 |
| top +2% | 2026-06-16 | ₹259.95 |
| 2nd base low | 2026-06-22 | ₹239.25 |
| Pivot | 2026-07-02 | ₹273.70 |
| Breakout | 2026-07-03 | ₹277.50 |
| Last close | 2026-12-07 | ₹203.96 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-05-13): only 28 sessions of history before the left peak | — n/a |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-05-13): only 28 sessions of history before the left peak | — n/a |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 6.3%; the stock's usual weekly range 10.6%); ranges 9.6%, 11.6%, 15.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-19) traded 80.3% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-06-16 over ₹256.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +1.5% over that pivot, to ₹259.95 on 2026-06-16 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹239.25 is 6.5% under the first base's pivot ₹256.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 12 sessions (2.4 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-07-03 the stock closed at a 52-week high; the Nifty 500 stood 3.3% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +53.4% against the 50-day average on 2026-07-03 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹277.50, +1.4% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-05-13 | Breakout on 2026-06-16 over the pivot ₹256.00 on volume +57.0% vs normal; last close ₹203.96, -20.3% from the pivot | no | vs market, base length, second bottom |
| Ascending base | 2026-03-30 | Breakout on 2026-05-04 over the pivot ₹193.00; last close ₹203.96, +5.7% from the pivot | no | three pullbacks, higher lows, market pullbacks |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
