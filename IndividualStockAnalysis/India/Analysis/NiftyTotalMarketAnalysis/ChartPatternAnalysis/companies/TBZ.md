# TBZ — TRIB BHIMJI ZAVERI LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**High tight flag: Breakout on 2026-10-15 over the pivot ₹698.60 on volume -88.9% vs normal; last close ₹532.50, -23.8% from the pivot — since fallen below the base's last low.** Does not qualify — fails breakout volume.

**§11:** -23.8% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/TBZ.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 890). It ranks 890 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +216.5%, Nifty 500 +1.6%, Nifty Microcap 250 +11.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2012-05-09 (14.6 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.24x the average day of the 10 weeks before them — lighter — week by week 0.37x → 0.20x → 0.17x (falling), while the price went -3.1%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (383,840 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 143,346 | 0.37x | +3.1% |
| 2026-12-04 | 5 | 75,134 | 0.20x | +0.0% |
| 2026-12-11 | 5 | 66,069 | 0.17x | -6.0% |
| **The 3 weeks** | 14 | 91,386 | **0.24x** | **-3.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹532.50 | ₹789.00 | ₹110.50 | 32.5% | ₹608.99 | ₹410.83 | 169,050 |

## The pattern: High tight flag

| Point | Date | Price |
|---|---|---:|
| pole start ₹232.50 | 2026-08-12 | ₹232.50 |
| flag top +200% | 2026-09-23 | ₹698.60 |
| flag low −23% | 2026-10-09 | ₹540.75 |
| Pivot | 2026-09-23 | ₹698.60 |
| Breakout | 2026-10-15 | ₹723.00 |
| Last close | 2026-12-11 | ₹532.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 532.2% from ₹110.50 (2026-03-30) to ₹698.60 (2026-09-23) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 5.4%; the stock's usual weekly range 9.0%); ranges 17.2%, 8.6%, 14.2%, 20.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-09) traded 63.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-04); 0 such down week(s) | ✅ pass |
| Pole · core | The stock moves 100%–120% in a very short period: the pole. | up 200.5% from ₹232.50 (2026-08-12) to ₹698.60 (2026-09-23) | ✅ pass |
| Pole · core | … in 4–8 weeks. | 29 sessions (5.8 weeks) | ✅ pass |
| Flag · core | It then corrects sideways no more than 10%–25%: the flag. | 22.6% from the top ₹698.60 to the flag's low ₹540.75 (2026-10-09) | ✅ pass |
| Flag | … usually in 3, 4, 5 weeks. | 3.0 weeks | ✅ pass |
| Flag · core | Volume subsides at the flag. | the flag's average daily volume is 10.7% of the pole's | ✅ pass |
| Flag | Tight closes at the flag. | the flag's 4 weekly closes lie within 27.6% of one another | ❌ **fail** |
| Market | It occurs in few stocks during a bull market. | the Nifty 500 was in a mixed phase when the pole topped (2026-09-23) | ❌ **fail** |
| Pivot and breakout · core | Volume suddenly rises at the buy point (at least 40–50% above normal, the cup's measure). | -88.9% against the 50-day average on 2026-10-15 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹723.00, +3.5% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 22.6% down from the top, 0.5 months from the start (2026-09-23) to the low (2026-10-09) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-09), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 109 (first third = 100); +7.7% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-10-14) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-10-14: the stock +388.6%, the Nifty 500 -0.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +51.1% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| High tight flag | 2026-07-29 | Breakout on 2026-08-26 over the pivot ₹295.70 on volume +73.4% vs normal; last close ₹532.50, +80.1% from the pivot | no | pole weeks |
| Base on top of base | 2026-06-02 | Breakout on 2026-06-16 over the pivot ₹192.02 on volume +125.3% vs normal; last close ₹532.50, +177.3% from the pivot | no | clear uptrend, short advance, second length, market new lows, consolidation, rs recovery |
| Flat base | 2026-04-16 | Breakout on 2026-05-29 over the pivot ₹157.00 on volume +2205.2% vs normal; last close ₹532.50, +239.2% from the pivot | no | clear uptrend, flat depth, sideways, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
