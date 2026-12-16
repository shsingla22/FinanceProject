# ATUL — Atul Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-08-10 over the pivot ₹6,829.00 on volume +1.4% vs normal; last close ₹4,995.50, -26.8% from the pivot.** Does not qualify — fails prior uptrend, depth, breakout volume, rs in base, rs recovery.

**§11:** -26.9% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/ATUL.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -14.8%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1998-05-06 (28.6 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.44x the average day of the 10 weeks before them — heavier — week by week 1.70x → 1.44x → 0.82x (falling), while the price went -3.2%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (46,079 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 78,127 | 1.70x | -3.0% |
| 2026-12-11 | 5 | 66,551 | 1.44x | +1.0% |
| 2026-12-15 (in progress) | 2 | 37,688 | 0.82x | -1.2% |
| **The 3 weeks** | 12 | 66,564 | **1.44x** | **-3.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹4,995.50 | ₹7,180.00 | ₹4,916.00 | 30.4% | ₹5,253.35 | ₹6,030.35 | 52,492 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹7,180.00 | 2026-05-07 | ₹7,180.00 |
| 1st bottom | 2026-06-02 | ₹6,539.00 |
| middle of the W | 2026-06-05 | ₹6,829.00 |
| 2nd bottom -2.1% | 2026-06-19 | ₹6,401.50 |
| Pivot | 2026-06-05 | ₹6,829.00 |
| Breakout | 2026-08-10 | ₹6,854.00 |
| Last close | 2026-12-15 | ₹4,995.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 7.8% under the year's high ₹7,788.00 (2025-07-07); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 29.1% from ₹5,560.50 (2026-01-21) to ₹7,180.00 (2026-05-07) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.1%; the stock's usual weekly range 5.2%); ranges 7.4%, 6.8%, 6.1%, 7.1%, 5.2%, 3.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-25) traded 23.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-24, 2026-07-31); 1 such down week(s) (2026-07-17) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 10.8% from the peak ₹7,180.00 (2026-05-07) to the low ₹6,401.50 | ❌ **fail** |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 10.8% against the Nifty 500's 4.7% over the same weeks: 2.3x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.1 months, 2026-05-07 to 2026-08-10 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹6,401.50 (2026-06-19) is -2.1% against the first ₹6,539.00 (2026-06-02) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹6,829.00 (2026-06-05) is 4.9% below the peak ₹7,180.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹6,829.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +1.4% against the 50-day average on 2026-08-10 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹6,854.00, +0.4% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 10.8% down from the top, 1.4 months from the start (2026-05-07) to the second bottom (2026-06-19) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 13.0 weeks, 2026-05-07 to 2026-08-07 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-07-17); 2 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-06-05), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 92 then 91 (first third = 100); -6.8% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 16.4% over 9 weeks (2026-05-15 → 2026-07-17) and has improved for 3 weeks since; still 9.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-08-07: the stock +13.6%, the Nifty 500 +3.8% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -1.0% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2025-12-19 | Breakout on 2026-05-06 over the pivot ₹7,054.00 on volume -5.1% vs normal; last close ₹4,995.50, -29.2% from the pivot — since fallen below the base's last low (the same base also meets the base on top of base and base on top of base rules) | no | clear uptrend, breakout volume |
| Cup with handle | 2026-02-27 | Breakout on 2026-04-15 over the pivot ₹6,538.00 on volume -14.1% vs normal; last close ₹4,995.50, -23.6% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume |
| Double bottom | 2026-02-27 | Breakout on 2026-04-15 over the pivot ₹6,538.00 on volume -14.1% vs normal; last close ₹4,995.50, -23.6% from the pivot (another base of the same kind, from 2026-02-03, broke out the same day) | no | clear uptrend, depth, base length, breakout volume |
| Double bottom | 2025-09-18 | Breakout on 2026-02-03 over the pivot ₹6,254.00 on volume +313.6% vs normal; last close ₹4,995.50, -20.1% from the pivot | no | clear uptrend, vs market, rs recovery, rs outperform |
| Double bottom | 2025-11-18 | Breakout on 2025-12-23 over the pivot ₹6,011.00 on volume +60.3% vs normal; last close ₹4,995.50, -16.9% from the pivot | no | clear uptrend, depth, vs market, base length, second bottom, rs recovery, rs outperform |
| Cup with handle | 2025-11-18 | Breakout on 2025-12-19 over the pivot ₹5,945.00 on volume +253.7% vs normal; last close ₹4,995.50, -16.0% from the pivot — since fallen below the base's last low | no | clear uptrend, depth, vs market, rounded, base length, upper half, above 10wk, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
