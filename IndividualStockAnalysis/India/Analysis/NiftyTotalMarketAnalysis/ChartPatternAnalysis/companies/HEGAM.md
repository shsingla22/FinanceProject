# HEGAM — HEG Advanced Materials Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**High tight flag: Flag forming for 6 sessions; pivot ₹384.90 is 14.3% above the last close ₹336.60.** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/HEGAM.png)

**The market around it.** It ranks 862 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +75.7%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-05-10 (31.6 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 5.01x the average day of the 10 weeks before them — heavier — week by week 10.33x → 1.30x → 0.97x (falling), while the price went +17.8%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (3,138,180 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 32,431,078 | 10.33x | +23.8% |
| 2026-12-11 | 5 | 4,086,864 | 1.30x | +2.4% |
| 2026-12-15 (in progress) | 2 | 3,031,818 | 0.97x | -7.1% |
| **The 3 weeks** | 12 | 15,721,112 | **5.01x** | **+17.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹336.60 | ₹384.90 | ₹168.08 | 12.6% | ₹282.81 | ₹243.41 | 6,455,622 |

## The pattern: High tight flag

| Point | Date | Price |
|---|---|---:|
| pole start ₹191.71 | 2026-10-23 | ₹191.71 |
| flag top +101% | 2026-12-08 | ₹384.90 |
| flag low −14% | 2026-12-15 | ₹329.70 |
| Pivot | 2026-12-08 | ₹384.90 |
| Last close | 2026-12-15 | ₹336.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 129.0% from ₹168.08 (2026-03-23) to ₹384.90 (2026-12-08) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 5.4%; the stock's usual weekly range 9.0%); ranges 10.0%, 11.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 45.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-27, 2026-12-04); 0 such down week(s) | ✅ pass |
| Pole · core | The stock moves 100%–120% in a very short period: the pole. | up 100.8% from ₹191.71 (2026-10-23) to ₹384.90 (2026-12-08) | ✅ pass |
| Pole · core | … in 4–8 weeks. | 31 sessions (6.2 weeks) | ✅ pass |
| Flag · core | It then corrects sideways no more than 10%–25%: the flag. | 14.3% from the top ₹384.90 to the flag's low ₹329.70 (2026-12-15) | ✅ pass |
| Flag | … usually in 3, 4, 5 weeks. | 1.2 weeks | ❌ **fail** |
| Flag · core | Volume subsides at the flag. | the flag's average daily volume is 27.8% of the pole's | ✅ pass |
| Flag | Tight closes at the flag. | the flag's 2 weekly closes lie within 7.6% of one another | ✅ pass |
| Market | It occurs in few stocks during a bull market. | the Nifty 500 was in uptrend when the pole topped (2026-12-08) | ✅ pass |
| Pivot and breakout · core | Volume suddenly rises at the buy point (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.3% down from the top, 0.2 months from the start (2026-12-08) to the low (2026-12-15) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-12-15), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the base is too short to read a trend in the RS line | — n/a |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 7.0% under its 52-week high (2026-12-11) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +73.7%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +11.4% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-09-07 | Breakout on 2026-10-06 over the pivot ₹251.95 on volume +19.3% vs normal; last close ₹336.60, +33.6% from the pivot | no | vs market, rounded, base length, upper half, above 10wk, breakout volume, consolidation |
| Flat base | 2026-06-18 | Breakout on 2026-07-13 over the pivot ₹201.85 on volume +195.8% vs normal; last close ₹336.60, +66.8% from the pivot | no | clear uptrend, prior uptrend, flat length, consolidation, rs recovery, rs outperform |
| Double bottom | 2025-12-31 | Breakout on 2026-04-16 over the pivot ₹214.20 on volume +153.7% vs normal; last close ₹336.60, +57.1% from the pivot | no | vs market, second bottom, handle length, upper half, above 10wk, handle drop |
| Base on top of base | 2025-10-30 | Breakout on 2025-12-31 over the pivot ₹216.54 on volume +1204.3% vs normal; last close ₹336.60, +55.4% from the pivot (the same base also meets the flat base rules) | no | on top, market new lows |
| Double bottom | 2025-11-03 | Breakout on 2025-12-29 over the pivot ₹207.67 on volume +458.2% vs normal; last close ₹336.60, +62.1% from the pivot | no | vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
