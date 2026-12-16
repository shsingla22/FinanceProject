# CRISIL — CRISIL Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-10-22 over the pivot ₹4,706.20 on volume +237.4% vs normal; last close ₹3,880.90, -17.5% from the pivot.** Does not qualify — fails clear uptrend, depth, base length.

**§11:** -17.5% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/CRISIL.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -11.8%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-06-28 (31.5 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.89x the average day of the 10 weeks before them — about the same — week by week 1.23x → 0.70x → 0.52x (falling), while the price went -1.1%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (56,208 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 69,137 | 1.23x | -0.2% |
| 2026-12-11 | 5 | 39,612 | 0.70x | -1.2% |
| 2026-12-15 (in progress) | 2 | 29,000 | 0.52x | +0.2% |
| **The 3 weeks** | 12 | 50,145 | **0.89x** | **-1.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,880.90 | ₹4,872.70 | ₹3,686.00 | 20.3% | ₹4,233.56 | ₹4,304.20 | 54,928 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹4,872.00 | 2026-09-04 | ₹4,872.00 |
| 1st bottom | 2026-09-16 | ₹4,494.20 |
| middle of the W | 2026-09-28 | ₹4,706.20 |
| 2nd bottom -3.3% | 2026-10-01 | ₹4,345.00 |
| Pivot | 2026-09-28 | ₹4,706.20 |
| Breakout | 2026-10-22 | ₹4,777.20 |
| Last close | 2026-12-15 | ₹3,880.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 4.8% under the year's high ₹5,115.00 (2025-09-17); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 32.2% from ₹3,686.00 (2026-04-02) to ₹4,872.00 (2026-09-04) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 3.2%; the stock's usual weekly range 5.4%); ranges 8.2%, 4.4%, 5.9%, 7.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-16) traded 40.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 10.8% from the peak ₹4,872.00 (2026-09-04) to the low ₹4,345.00 | ❌ **fail** |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 10.8% against the Nifty 500's 6.0% over the same weeks: 1.8x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.6 months, 2026-09-04 to 2026-10-22 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹4,345.00 (2026-10-01) is -3.3% against the first ₹4,494.20 (2026-09-16) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹4,706.20 (2026-09-28) is 3.4% below the peak ₹4,872.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹4,706.20 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +237.4% against the 50-day average on 2026-10-22 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹4,777.20, +1.5% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 10.8% down from the top, 0.9 months from the start (2026-09-04) to the second bottom (2026-10-01) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 6.2 weeks, 2026-09-04 to 2026-10-21 — a square box (4–7 weeks, 10.8% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-09-25), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 101 (first third = 100); +1.7% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-10-21) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-10-21: the stock +5.8%, the Nifty 500 -4.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +2.2% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-22 | Breakout on 2026-08-06 over the pivot ₹4,540.00 on volume +47.2% vs normal; last close ₹3,880.90, -14.5% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-04-21 | Breakout on 2026-07-22 over the pivot ₹4,379.50 on volume +767.5% vs normal; last close ₹3,880.90, -11.4% from the pivot (another base of the same kind, from 2025-10-28, broke out the same day) | no | clear uptrend, prior uptrend, depth, vs market, second bottom, rs recovery, rs outperform |
| Flat base | 2026-04-21 | Breakout on 2026-07-22 over the pivot ₹4,463.90 on volume +767.5% vs normal; last close ₹3,880.90, -13.1% from the pivot | no | clear uptrend, prior uptrend, flat depth, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
