# WELSPUNLIV — Welspun Living Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-11-20 over the pivot ₹267.50 on volume +194.8% vs normal; last close ₹284.95, +6.5% from the pivot.** Does not qualify — fails second length, market new lows.

![weekly chart with the general market](../charts/WELSPUNLIV.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +100.7%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹284.95 | ₹293.90 | ₹107.10 | 3.0% | ₹249.78 | ₹200.27 | 8,014,616 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-03 | ₹253.09 |
| top +9% | 2026-11-04 | ₹267.42 |
| 2nd base low | 2026-11-06 | ₹239.88 |
| Pivot | 2026-11-17 | ₹267.50 |
| Breakout | 2026-11-20 | ₹268.78 |
| Last close | 2026-12-07 | ₹284.95 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-10-07): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-10-07): up 129.2% from ₹107.10 (2026-03-30) to ₹245.50 (2026-10-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 5.2%; the stock's usual weekly range 8.7%); ranges 17.7%, 5.9%, 11.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 23.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-11-03 over ₹245.50 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +8.9% over that pivot, to ₹267.42 on 2026-11-04 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹239.88 is 2.3% under the first base's pivot ₹245.50 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 12 sessions (2.4 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-11-20 the stock closed at a 52-week high; the Nifty 500 stood 0.0% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +194.8% against the 50-day average on 2026-11-20 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹268.78, +0.5% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-10-07 | Breakout on 2026-11-03 over the pivot ₹245.50 on volume +588.5% vs normal; last close ₹284.95, +16.1% from the pivot | no | flat length, flat depth |
| Base on top of base | 2026-09-07 | Breakout on 2026-09-22 over the pivot ₹218.20 on volume -9.8% vs normal; last close ₹284.95, +30.6% from the pivot | no | short advance, second length, breakout volume |
| Flat base | 2026-07-13 | Breakout on 2026-08-20 over the pivot ₹182.90 on volume +283.2% vs normal; last close ₹284.95, +55.8% from the pivot | no | flat depth |
| Double bottom | 2026-07-13 | Breakout on 2026-08-18 over the pivot ₹168.63 on volume +1110.6% vs normal; last close ₹284.95, +69.0% from the pivot | no | vs market, base length, second bottom |
| Base on top of base | 2026-05-21 | Breakout on 2026-06-18 over the pivot ₹147.49 on volume +1324.1% vs normal; last close ₹284.95, +93.2% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows |
| Flat base | 2026-04-22 | Breakout on 2026-05-15 over the pivot ₹139.00 on volume +520.0% vs normal; last close ₹284.95, +105.0% from the pivot | no | clear uptrend, prior uptrend, flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
