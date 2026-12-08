# CLEAN — Clean Science and Technology Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-09-02 over the pivot ₹854.40 on volume +183.9% vs normal; last close ₹668.05, -21.8% from the pivot — since fallen below the base's last low.** Does not qualify — fails clear uptrend, on top, market new lows.

![weekly chart with the general market](../charts/CLEAN.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -27.0%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹668.05 | ₹920.30 | ₹645.05 | 27.4% | ₹712.77 | ₹765.55 | 232,557 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-06-22 | ₹821.10 |
| top +5% | 2026-06-22 | ₹854.40 |
| 2nd base low | 2026-07-20 | ₹715.50 |
| Pivot | 2026-06-22 | ₹854.40 |
| Breakout | 2026-09-02 | ₹863.15 |
| Last close | 2026-12-07 | ₹668.05 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-05-08): the left peak is 43.8% under the year's high ₹1,600.00 (2025-05-30) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-05-08): up 38.0% from ₹652.00 (2026-03-30) to ₹899.50 (2026-05-08) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.5%; the stock's usual weekly range 5.8%); ranges 3.2%, 8.6%, 6.4%, 4.1%, 3.9%, 7.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-31) traded 33.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-07); 1 such down week(s) (2026-06-25) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-06-22 over ₹817.60 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +4.5% over that pivot, to ₹854.40 on 2026-06-22 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹715.50 is 12.5% under the first base's pivot ₹817.60 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 51 sessions (10.2 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-09-02 the stock did not close at a 52-week high; the Nifty 500 stood 3.6% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +183.9% against the 50-day average on 2026-09-02 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹863.15, +1.0% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-13 | Breakout on 2026-09-02 over the pivot ₹848.90 on volume +183.9% vs normal; last close ₹668.05, -21.3% from the pivot — since fallen below the base's last low | no | clear uptrend, second length, market new lows |
| Double bottom | 2026-06-22 | Breakout on 2026-08-11 over the pivot ₹809.00 on volume +29.9% vs normal; last close ₹668.05, -17.4% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume |
| Cup with handle | 2026-05-08 | Breakout on 2026-06-22 over the pivot ₹817.60 on volume +1047.2% vs normal; last close ₹668.05, -18.3% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk |
| Double bottom | 2026-05-08 | Breakout on 2026-06-22 over the pivot ₹817.60 on volume +1047.2% vs normal; last close ₹668.05, -18.3% from the pivot | no | clear uptrend, vs market, base length |
| Flat base | 2026-03-06 | Breakout on 2026-04-23 over the pivot ₹787.40 on volume +3013.3% vs normal; last close ₹668.05, -15.2% from the pivot | no | clear uptrend, prior uptrend, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
