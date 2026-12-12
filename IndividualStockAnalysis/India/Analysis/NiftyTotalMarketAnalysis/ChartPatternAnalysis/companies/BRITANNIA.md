# BRITANNIA — Britannia Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-11-26 over the pivot ₹5,098.30 on volume +187.9% vs normal; last close ₹4,904.20, -3.8% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, upper half, above 10wk, no wedge, rs in base, rs recovery, rs outperform.

**§11:** -3.8% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/BRITANNIA.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -16.5%, Nifty 500 +2.0%, Nifty 100 +0.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1998-11-05 (28.1 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.92x the average day of the 10 weeks before them — heavier — week by week 1.96x → 2.04x → 1.53x (mixed), while the price went +0.1%: **heavier volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (287,516 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 563,220 | 1.96x | +3.4% |
| 2026-12-04 | 5 | 586,187 | 2.04x | -3.3% |
| 2026-12-08 (in progress) | 2 | 440,462 | 1.53x | +0.1% |
| **The 3 weeks** | 11 | 551,340 | **1.92x** | **+0.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹4,904.20 | ₹6,271.00 | ₹4,499.90 | 21.8% | ₹4,806.56 | ₹5,092.62 | 350,585 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹5,689.50 | 2026-08-13 | ₹5,689.50 |
| cup low −21% ₹4,499.90 | 2026-10-28 | ₹4,499.90 |
| Pivot | 2026-11-06 | ₹5,098.30 |
| Breakout | 2026-11-26 | ₹5,185.00 |
| Last close | 2026-12-08 | ₹4,904.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 10.2% under the year's high ₹6,336.00 (2025-09-04) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 13.0% from ₹5,035.00 (2026-06-04) to ₹5,689.50 (2026-08-13) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 2.4%; the stock's usual weekly range 3.9%); ranges 10.7%, 2.8%, 4.9%, 7.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 69.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-27); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 20.9% from the left peak ₹5,689.50 (2026-08-13) to the low ₹4,499.90 (2026-10-28) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 20.9% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 20.9% against the Nifty 500's 9.4% over the same weeks: 2.2x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 6 of the cup's 13 weekly closes (46.2%) in its lower third (≤ ₹4,896.43) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 3.4 months, 2026-08-13 to 2026-11-26 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 13 sessions (2.6 weeks) from 2026-11-06 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹4,673.20 on 2026-11-18, 0.8% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 14.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹4,673.20 against the base's midpoint ₹5,094.70 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹4,673.20 against the 10-week average ₹4,768.51 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 8.3% from the pivot ₹5,098.30 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹5,098.30 is 10.4% below the left peak ₹5,689.50 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +187.9% against the 50-day average on 2026-11-26 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹5,185.00, +1.7% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 20.9% down from the top, 2.5 months from the start (2026-08-13) to the low (2026-10-28) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 14.2 weeks, 2026-08-13 to 2026-11-25 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-01), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 92 (first third = 100); -10.3% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 26.3% over 35 weeks (2026-03-13 → 2026-11-13) and has improved for 2 weeks since; still 22.2% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-11-25: the stock -4.7%, the Nifty 500 +4.8% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -1.2% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-10-15 | Breakout on 2026-11-26 over the pivot ₹5,098.30 on volume +187.9% vs normal; last close ₹4,904.20, -3.8% from the pivot | no | clear uptrend, prior uptrend, rs recovery, rs outperform |
| Cup with handle | 2025-09-04 | Breakout on 2026-02-18 over the pivot ₹6,156.00 on volume -36.9% vs normal; last close ₹4,904.20, -20.3% from the pivot — since fallen below the base's last low | no | depth, rounded, shakeout, upper half, no wedge, breakout volume, heavy selling, three bottoms |
| Double bottom | 2025-09-04 | Breakout on 2026-02-11 over the pivot ₹5,975.50 on volume +158.8% vs normal; last close ₹4,904.20, -17.9% from the pivot — since fallen below the base's last low | no | depth, shakeout, upper half, above 10wk, heavy selling, three bottoms |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
