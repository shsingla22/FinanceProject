# EMIL — Electronics Mart India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**High tight flag: Breakout on 2026-09-30 over the pivot ₹204.50 on volume +87.0% vs normal; last close ₹129.36, -36.7% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules).** Does not qualify — fails pole gain, pole weeks.

**§11:** -36.7% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/EMIL.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +14.6%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2022-10-17 (4.2 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.42x the average day of the 10 weeks before them — lighter — week by week 0.62x → 0.28x → 0.27x (falling), while the price went -1.5%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (3,049,048 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 1,894,516 | 0.62x | +4.1% |
| 2026-12-11 | 5 | 846,629 | 0.28x | -2.4% |
| 2026-12-15 (in progress) | 2 | 833,209 | 0.27x | -3.1% |
| **The 3 weeks** | 12 | 1,281,012 | **0.42x** | **-1.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹129.36 | ₹212.64 | ₹84.90 | 39.2% | ₹144.41 | ₹151.73 | 2,244,694 |

## The pattern: High tight flag

| Point | Date | Price |
|---|---|---:|
| pole start ₹100.45 | 2026-06-11 | ₹100.45 |
| flag top +96% | 2026-08-13 | ₹196.74 |
| flag low −15% | 2026-09-04 | ₹167.54 |
| Pivot | 2026-09-28 | ₹204.50 |
| Breakout | 2026-09-30 | ₹205.36 |
| Last close | 2026-12-15 | ₹129.36 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 131.7% from ₹84.90 (2026-01-27) to ₹196.74 (2026-08-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 5.4%; the stock's usual weekly range 9.0%); ranges 7.7%, 8.9%, 13.5%, 14.9%, 8.0%, 9.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-04) traded 16.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-03, 2026-07-31, 2026-08-07, 2026-08-14); 0 such down week(s) | ✅ pass |
| Pole · core | The stock moves 100%–120% in a very short period: the pole. | up 95.9% from ₹100.45 (2026-06-11) to ₹196.74 (2026-08-13) | ❌ **fail** |
| Pole · core | … in 4–8 weeks. | 44 sessions (8.8 weeks) | ❌ **fail** |
| Flag · core | It then corrects sideways no more than 10%–25%: the flag. | 14.8% from the top ₹196.74 to the flag's low ₹167.54 (2026-09-04) | ✅ pass |
| Flag | … usually in 3, 4, 5 weeks. | 6.6 weeks | ❌ **fail** |
| Flag · core | Volume subsides at the flag. | the flag's average daily volume is 38.2% of the pole's | ✅ pass |
| Flag | Tight closes at the flag. | the flag's 8 weekly closes lie within 17.4% of one another | ❌ **fail** |
| Market | It occurs in few stocks during a bull market. | the Nifty 500 was in a mixed phase when the pole topped (2026-08-13) | ❌ **fail** |
| Pivot and breakout · core | Volume suddenly rises at the buy point (at least 40–50% above normal, the cup's measure). | +87.0% against the 50-day average on 2026-09-30 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹205.36, +0.4% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.8% down from the top, 0.7 months from the start (2026-08-13) to the low (2026-09-04) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-08-14, 2026-09-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 103 then 112 (first third = 100); +8.0% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 2.1% under its 52-week high (2026-09-25) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-09-29: the stock +109.2%, the Nifty 500 +2.9% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +9.3% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-13 | Breakout on 2026-09-25 over the pivot ₹196.40 on volume -8.6% vs normal; last close ₹129.36, -34.1% from the pivot | no | vs market, base length, breakout volume |
| Saucer with handle | 2025-10-23 | Breakout on 2026-08-05 over the pivot ₹143.65 on volume +892.1% vs normal; last close ₹129.36, -9.9% from the pivot | no | clear uptrend, saucer shallow, vs market |
| Double bottom | 2026-07-03 | Breakout on 2026-08-05 over the pivot ₹136.00 on volume +892.1% vs normal; last close ₹129.36, -4.9% from the pivot | no | clear uptrend, vs market, base length, rs in base |
| Flat base | 2026-07-03 | Breakout on 2026-08-05 over the pivot ₹143.65 on volume +892.1% vs normal; last close ₹129.36, -9.9% from the pivot | no | clear uptrend, flat length, rs in base |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
