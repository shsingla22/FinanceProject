# TCI — TRANSPORT CORPN OF INDIA

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-02-01 over the pivot ₹1,095.20 on volume -13.2% vs normal; last close ₹799.55, -27.0% from the pivot — since fallen below the base's last low.** Does not qualify — fails clear uptrend, prior uptrend, flat length, breakout volume, rs recovery, rs outperform.

**§11:** -27.0% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/TCI.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 719). Its size segment is the Nifty Microcap 250. Over the last year: the stock -26.6%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2002-01-21 (24.9 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.75x the average day of the 10 weeks before them — heavier — week by week 2.77x → 1.44x → 0.51x (falling), while the price went -0.1%: **heavier volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (188,801 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 523,410 | 2.77x | -6.3% |
| 2026-12-04 | 5 | 270,974 | 1.44x | +4.0% |
| 2026-12-08 (in progress) | 2 | 96,760 | 0.51x | +2.5% |
| **The 3 weeks** | 11 | 331,094 | **1.75x** | **-0.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹799.55 | ₹1,129.00 | ₹702.05 | 29.2% | ₹828.95 | ₹881.65 | 244,179 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹1,095.20 | 2026-01-01 | ₹1,095.20 |
| low −13% | 2026-01-21 | ₹957.60 |
| Pivot | 2026-01-01 | ₹1,095.20 |
| Breakout | 2026-02-01 | ₹1,095.50 |
| Last close | 2026-12-08 | ₹799.55 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 15.0% under the year's high ₹1,289.00 (2025-07-18) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 25.0% from ₹876.00 (2025-03-03) to ₹1,095.20 (2026-01-01) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 3.5%; the stock's usual weekly range 5.8%); ranges 3.5%, 3.8%, 5.4%, 7.5%, 13.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-01-23) traded 129.5% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 20 sessions (4.0 weeks) from 2026-01-01 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 12.6% from the base's high ₹1,095.20 to its low ₹957.60 (2026-01-21) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 12.6% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -8.3% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -8.5% from the cup with handle pivot ₹1,197.20 (breakout 2025-07-10) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | -13.2% against the 50-day average on 2026-02-01 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,095.50, +0.0% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 12.6% down from the top, 0.7 months from the start (2026-01-01) to the low (2026-01-21) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.0 weeks, 2026-01-01 to 2026-01-30 — a square box (4–7 weeks, 12.6% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-01-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 103 (first third = 100); +2.7% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 19.2% over 26 weeks (2025-07-18 → 2026-01-16) and has improved for 2 weeks since; still 14.1% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-01-30: the stock -11.0%, the Nifty 500 +1.0% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +5.3% over the base's last 6 weeks | ✅ pass |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
