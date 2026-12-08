# MILKYMIST — MILKY MIST DAIRY FOOD L

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**High tight flag: Breakout on 2026-11-25 over the pivot ₹342.40 on volume +39.6% vs normal; last close ₹329.40, -3.8% from the pivot.** Does not qualify — fails breakout volume.

![weekly chart with the general market](../charts/MILKYMIST.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 317). Its size segment is the Nifty Smallcap 250. Over the last year: the stock +81.5%, Nifty 500 +3.3%, Nifty Smallcap 250 -1.2%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹329.40 | ₹372.00 | ₹165.00 | 11.5% | ₹316.30 | — | 1,350,322 |

## The pattern: High tight flag

| Point | Date | Price |
|---|---|---:|
| pole start ₹165.00 | 2026-08-18 | ₹165.00 |
| flag top +108% | 2026-10-08 | ₹342.40 |
| flag low −24% | 2026-10-23 | ₹259.25 |
| Pivot | 2026-10-08 | ₹342.40 |
| Breakout | 2026-11-25 | ₹345.40 |
| Last close | 2026-12-07 | ₹329.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | only 35 sessions of history before the left peak | — n/a |
| General · core | Look for at least a 30% increase in the prior uptrend. | only 35 sessions of history before the left peak | — n/a |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | too little history for the stock's usual weekly range | — n/a |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 80.0% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Pole · core | The stock moves 100%–120% in a very short period: the pole. | up 107.5% from ₹165.00 (2026-08-18) to ₹342.40 (2026-10-08) | ✅ pass |
| Pole · core | … in 4–8 weeks. | 35 sessions (7.0 weeks) | ✅ pass |
| Flag · core | It then corrects sideways no more than 10%–25%: the flag. | 24.3% from the top ₹342.40 to the flag's low ₹259.25 (2026-10-23) | ✅ pass |
| Flag | … usually in 3, 4, 5 weeks. | 6.4 weeks | ❌ **fail** |
| Flag · core | Volume subsides at the flag. | the flag's average daily volume is 4.8% of the pole's | ✅ pass |
| Flag | Tight closes at the flag. | the flag's 8 weekly closes lie within 32.4% of one another | ❌ **fail** |
| Market | It occurs in few stocks during a bull market. | the Nifty 500 was in correction when the pole topped (2026-10-08) | ❌ **fail** |
| Pivot and breakout · core | Volume suddenly rises at the buy point (at least 40–50% above normal, the cup's measure). | +39.6% against the 50-day average on 2026-11-25 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹345.40, +0.9% over the pivot, in the lower half of the day's range | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-10-08 | Breakout on 2026-11-20 over the pivot ₹319.70 on volume -66.8% vs normal; last close ₹329.40, +3.0% from the pivot | no | vs market, rounded, base length, upper half, above 10wk, no wedge, breakout volume |
| Flat base | 2026-10-30 | Breakout on 2026-11-20 over the pivot ₹319.70 on volume -66.8% vs normal; last close ₹329.40, +3.0% from the pivot | no | flat length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
