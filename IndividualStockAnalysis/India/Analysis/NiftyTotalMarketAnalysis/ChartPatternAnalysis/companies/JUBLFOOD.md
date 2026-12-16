# JUBLFOOD — Jubilant Foodworks Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 76 sessions; pivot ₹465.00 is 8.3% above the last close ₹429.30.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/JUBLFOOD.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -26.4%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2010-02-08 (16.8 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.01x the average day of the 10 weeks before them — about the same — week by week 0.68x → 0.83x → 2.25x (rising), while the price went +1.5%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,886,119 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 1,286,022 | 0.68x | -2.2% |
| 2026-12-11 | 5 | 1,572,973 | 0.83x | +0.3% |
| 2026-12-15 (in progress) | 2 | 4,239,398 | 2.25x | +3.4% |
| **The 3 weeks** | 12 | 1,897,814 | **1.01x** | **+1.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹429.30 | ₹606.35 | ₹397.30 | 29.2% | ₹423.81 | ₹442.90 | 1,972,081 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹527.85 | 2026-08-26 | ₹527.85 |
| 1st bottom | 2026-10-23 | ₹397.80 |
| middle of the W | 2026-11-08 | ₹465.00 |
| 2nd bottom -0.1% | 2026-12-07 | ₹397.30 |
| Pivot | 2026-11-08 | ₹465.00 |
| Last close | 2026-12-15 | ₹429.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 21.0% under the year's high ₹667.75 (2025-09-10) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 29.2% from ₹408.55 (2026-07-24) to ₹527.85 (2026-08-26) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 3.4%; the stock's usual weekly range 5.6%); ranges 5.0%, 6.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-20) traded 71.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 24.7% from the peak ₹527.85 (2026-08-26) to the low ₹397.30 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 24.7% against the Nifty 500's 9.0% over the same weeks: 2.7x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.6 months, 2026-08-26 to 2026-12-15 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹397.30 (2026-12-07) is -0.1% against the first ₹397.80 (2026-10-23) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹465.00 (2026-11-08) is 11.9% below the peak ₹527.85 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹465.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 24.7% down from the top, 3.4 months from the start (2026-08-26) to the second bottom (2026-12-07) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 15.2 weeks, 2026-08-26 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-11-13); 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-09), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | a head-and-shoulders bottom: shoulders 2026-10-01 ₹437.95 and 2026-11-09 ₹427.20, head 2026-10-23 ₹397.80 | ❌ **fail** |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 91 then 83 (first third = 100); -14.9% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 27.2% over 50 weeks (2025-12-26 → 2026-12-11) and has improved for 1 weeks since; still 24.6% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +1.6%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -7.6% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-08 | Right side of the W forming for 26 sessions; pivot ₹437.90 is 2.0% above the last close ₹429.30 | no | clear uptrend, prior uptrend, vs market, base length, second bottom, rs recovery, rs outperform |
| Flat base | 2026-11-08 | Flat base forming for 26 sessions; pivot ₹465.00 is 8.3% above the last close ₹429.30 | no | clear uptrend, prior uptrend, rs recovery, rs outperform |
| Base on top of base | 2026-08-05 | Second base forming for 91 sessions; pivot ₹527.85 is 23.0% above the last close ₹429.30 | no | clear uptrend, prior uptrend, on top, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-02-11 | Breakout on 2026-08-14 over the pivot ₹498.75 on volume +308.3% vs normal; last close ₹429.30, -13.9% from the pivot | no | clear uptrend, prior uptrend, heavy selling, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-04-23 | Breakout on 2026-08-03 over the pivot ₹457.40 on volume +48.6% vs normal; last close ₹429.30, -6.1% from the pivot | no | clear uptrend, prior uptrend, vs market, heavy selling, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
