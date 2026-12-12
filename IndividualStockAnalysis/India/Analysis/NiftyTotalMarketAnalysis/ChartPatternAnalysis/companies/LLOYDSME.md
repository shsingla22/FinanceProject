# LLOYDSME — Lloyds Metals And Energy Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Ascending base: Breakout on 2026-07-20 over the pivot ₹1,888.60 on volume +30.5% vs normal; last close ₹1,561.40, -17.3% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, prior uptrend, three pullbacks, breakout volume.

**§11:** -17.3% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/LLOYDSME.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +29.0%, Nifty 500 +2.0%, Nifty Midcap 150 +2.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2023-07-17 (3.4 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.56x the average day of the 10 weeks before them — heavier — week by week 2.09x → 1.18x → 1.43x (mixed), while the price went -9.4%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (400,975 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 839,115 | 2.09x | -9.7% |
| 2026-12-04 | 5 | 473,272 | 1.18x | -2.8% |
| 2026-12-08 (in progress) | 2 | 575,044 | 1.43x | +3.2% |
| **The 3 weeks** | 11 | 624,810 | **1.56x** | **-9.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,561.40 | ₹2,125.00 | ₹1,042.90 | 26.5% | ₹1,721.90 | ₹1,799.20 | 446,834 |

## The pattern: Ascending base

| Point | Date | Price |
|---|---|---:|
| high 1 | 2026-03-11 | ₹1,223.80 |
| −8% | 2026-03-16 | ₹1,119.90 |
| high 2 | 2026-05-06 | ₹1,846.00 |
| −11% | 2026-05-20 | ₹1,636.10 |
| high 3 | 2026-05-27 | ₹1,888.60 |
| −12% | 2026-06-11 | ₹1,670.00 |
| Pivot | 2026-05-27 | ₹1,888.60 |
| Breakout | 2026-07-20 | ₹1,907.90 |
| Last close | 2026-12-08 | ₹1,561.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 24.1% under the year's high ₹1,612.00 (2025-07-01) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 27.9% from ₹957.10 (2025-03-04) to ₹1,223.80 (2026-03-11) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.3%; the stock's usual weekly range 7.2%); ranges 5.9%, 3.7%, 7.1%, 7.2%, 6.6%, 5.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-03-13) traded 54.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-03-20); 1 such down week(s) (2026-05-08) | ❌ **fail** |
| Ascending base · core | Three 10%–20% pullbacks. | 8.5% (2026-03-11 → 2026-03-16); 11.4% (2026-05-06 → 2026-05-20); 11.6% (2026-05-27 → 2026-06-11) | ❌ **fail** |
| Ascending base · core | Each low in price during the sell-off higher than the preceding one. | ₹1,119.90 → ₹1,636.10 → ₹1,670.00 | ✅ pass |
| Market · core | Each pullback occurs due to the general market declining at the time. | Nifty 500 over each pullback: -2.5%; -2.4%; -3.7% | ✅ pass |
| Ascending base | It occurs midway along a move up, after the stock has run up off an earlier base. | a flat base broke out on 2025-12-23, -10.1% under the first high | ✅ pass |
| Ascending base | Examples run 11 and 13 weeks (SKILL: 9–18 weeks). | 17.2 weeks | ✅ pass |
| Pivot and breakout · core | The buy point is as soon as the stock makes a new high after the third pullback; volume at least 40–50% above normal (the cup's measure). | +30.5% against the 50-day average on 2026-07-20 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,907.90, +1.0% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 8.5% down from the top, 0.2 months from the start (2026-03-11) to the low (2026-03-16) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 17.2 weeks, 2026-03-11 to 2026-07-17 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-03-13), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 120 then 119 (first third = 100); +49.9% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-07-17) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-07-17: the stock +47.4%, the Nifty 500 -0.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +1.0% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-05-27 | Breakout on 2026-07-15 over the pivot ₹1,848.00 on volume +36.0% vs normal; last close ₹1,561.40, -15.5% from the pivot — since fallen below the base's last low | no | depth, vs market, rounded, base length, upper half, above 10wk, no wedge, breakout volume |
| Double bottom | 2026-05-27 | Breakout on 2026-07-15 over the pivot ₹1,848.00 on volume +36.0% vs normal; last close ₹1,561.40, -15.5% from the pivot — since fallen below the base's last low | no | depth, vs market, base length, second bottom, upper half, above 10wk, no wedge, breakout volume |
| Flat base | 2026-02-04 | Breakout on 2026-04-01 over the pivot ₹1,340.50 on volume +54.8% vs normal; last close ₹1,561.40, +16.5% from the pivot | no | clear uptrend, flat depth, rs recovery |
| Double bottom | 2026-02-04 | Breakout on 2026-03-25 over the pivot ₹1,304.00 on volume +42.3% vs normal; last close ₹1,561.40, +19.7% from the pivot | no | clear uptrend, base length, consolidation, rs recovery |
| Flat base | 2025-10-10 | Breakout on 2025-12-23 over the pivot ₹1,361.50 on volume +71.9% vs normal; last close ₹1,561.40, +14.7% from the pivot | no | clear uptrend, rs recovery, rs outperform |
| Cup with handle | 2025-10-10 | Breakout on 2025-12-10 over the pivot ₹1,277.00 on volume +37.1% vs normal; last close ₹1,561.40, +22.3% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, breakout volume, rs in base, rs recovery, rs outperform |
| Double bottom | 2025-10-10 | Breakout on 2025-12-10 over the pivot ₹1,277.00 on volume +37.1% vs normal; last close ₹1,561.40, +22.3% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
