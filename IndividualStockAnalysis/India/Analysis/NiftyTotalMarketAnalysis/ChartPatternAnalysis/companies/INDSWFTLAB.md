# INDSWFTLAB — IND SWIFT LABORATORIES LT

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**High tight flag: Flag forming for 47 sessions; pivot ₹426.60 is 34.6% above the last close ₹316.95.** Does not qualify — fails pole gain, flag depth, rs in base, rs recovery.

![weekly chart with the general market](../charts/INDSWFTLAB.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 963). It ranks 963 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +231.7%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1997-07-02 (29.4 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.38x the average day of the 10 weeks before them — lighter — week by week 0.44x → 0.39x → 0.22x (falling), while the price went -0.0%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (733,499 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 324,582 | 0.44x | -1.4% |
| 2026-12-04 | 5 | 282,869 | 0.39x | +2.9% |
| 2026-12-08 (in progress) | 2 | 164,221 | 0.22x | -1.5% |
| **The 3 weeks** | 11 | 276,465 | **0.38x** | **-0.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹316.95 | ₹426.60 | ₹87.15 | 25.7% | ₹338.25 | ₹288.62 | 594,374 |

## The pattern: High tight flag

| Point | Date | Price |
|---|---|---:|
| pole start ₹215.00 | 2026-07-31 | ₹215.00 |
| flag top +98% | 2026-09-30 | ₹424.75 |
| flag low −28% | 2026-11-26 | ₹307.55 |
| Pivot | 2026-10-30 | ₹426.60 |
| Last close | 2026-12-08 | ₹316.95 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 387.4% from ₹87.15 (2025-12-31) to ₹424.75 (2026-09-30) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 6 (range ≤ 6.8%; the stock's usual weekly range 11.3%); ranges 14.5%, 9.7%, 17.8%, 5.5%, 4.9%, 2.7% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 12.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-14, 2026-08-21, 2026-10-30); 0 such down week(s) | ✅ pass |
| Pole · core | The stock moves 100%–120% in a very short period: the pole. | up 97.6% from ₹215.00 (2026-07-31) to ₹424.75 (2026-09-30) | ❌ **fail** |
| Pole · core | … in 4–8 weeks. | 42 sessions (8.4 weeks) | ✅ pass |
| Flag · core | It then corrects sideways no more than 10%–25%: the flag. | 27.6% from the top ₹424.75 to the flag's low ₹307.55 (2026-11-26) | ❌ **fail** |
| Flag | … usually in 3, 4, 5 weeks. | 9.4 weeks | ❌ **fail** |
| Flag · core | Volume subsides at the flag. | the flag's average daily volume is 40.0% of the pole's | ✅ pass |
| Flag | Tight closes at the flag. | the flag's 11 weekly closes lie within 26.3% of one another | ❌ **fail** |
| Market | It occurs in few stocks during a bull market. | the Nifty 500 was in correction when the pole topped (2026-09-30) | ❌ **fail** |
| Pivot and breakout · core | Volume suddenly rises at the buy point (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 27.6% down from the top, 1.9 months from the start (2026-09-30) to the low (2026-11-26) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23, 2026-11-13), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 90 then 80 (first third = 100); -27.8% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 27.8% over 10 weeks (2026-10-01 → 2026-12-08) and has improved for 0 weeks since; still 27.8% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +102.2%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -22.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-07-13 | Breakout on 2026-08-11 over the pivot ₹242.00 on volume +663.4% vs normal; last close ₹316.95, +31.0% from the pivot | no | vs market, base length |
| High tight flag | 2026-07-13 | Breakout on 2026-08-11 over the pivot ₹248.45 on volume +663.4% vs normal; last close ₹316.95, +27.6% from the pivot (the same base also meets the flat base rules) | no | pole gain |
| Base on top of base | 2026-06-01 | Breakout on 2026-06-19 over the pivot ₹173.25 on volume +205.8% vs normal; last close ₹316.95, +82.9% from the pivot | no | second length, market new lows, consolidation |
| Base on top of base | 2026-02-16 | Breakout on 2026-06-01 over the pivot ₹161.00 on volume +415.9% vs normal; last close ₹316.95, +96.9% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, short advance, three bottoms |
| Double bottom | 2026-04-09 | Breakout on 2026-05-29 over the pivot ₹148.00 on volume +589.9% vs normal; last close ₹316.95, +114.2% from the pivot | no | vs market, base length, second bottom, consolidation, rs in base |
| Base on top of base | 2026-01-16 | Breakout on 2026-02-04 over the pivot ₹118.34 on volume +313.7% vs normal; last close ₹316.95, +167.8% from the pivot | no | clear uptrend, second length, consolidation |
| Double bottom | 2025-09-10 | Breakout on 2026-01-30 over the pivot ₹112.50 on volume +304.6% vs normal; last close ₹316.95, +181.7% from the pivot | no | clear uptrend, vs market |
| Double bottom | 2025-11-17 | Breakout on 2026-01-13 over the pivot ₹99.50 on volume +1761.5% vs normal; last close ₹316.95, +218.5% from the pivot | no | clear uptrend, vs market, base length, second bottom, upper half, above 10wk, handle drop, rs in base, rs outperform |
| Flat base | 2025-12-12 | Breakout on 2026-01-13 over the pivot ₹99.50 on volume +1761.5% vs normal; last close ₹316.95, +218.5% from the pivot | no | clear uptrend, flat length, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
