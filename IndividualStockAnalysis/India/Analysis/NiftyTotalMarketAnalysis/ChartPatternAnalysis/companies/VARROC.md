# VARROC — Varroc Engineering Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 58 sessions; pivot ₹867.00 is 9.1% above the last close ₹795.00.** Does not qualify — fails second bottom, rs in base.

![weekly chart with the general market](../charts/VARROC.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +24.7%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2018-07-06 (8.4 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.42x the average day of the 10 weeks before them — heavier — week by week 0.69x → 1.99x → 1.82x (mixed), while the price went +1.5%: **heavier volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (219,753 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 150,694 | 0.69x | +5.7% |
| 2026-12-11 | 5 | 437,973 | 1.99x | -0.1% |
| 2026-12-15 (in progress) | 2 | 400,606 | 1.82x | -3.9% |
| **The 3 weeks** | 12 | 312,045 | **1.42x** | **+1.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹795.00 | ₹912.20 | ₹462.00 | 12.8% | ₹800.66 | ₹752.32 | 226,581 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹912.20 | 2026-09-22 | ₹912.20 |
| 1st bottom | 2026-09-24 | ₹825.00 |
| middle of the W | 2026-09-30 | ₹867.00 |
| 2nd bottom -4.9% | 2026-10-09 | ₹784.65 |
| Pivot | 2026-09-30 | ₹867.00 |
| Last close | 2026-12-15 | ₹795.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 97.4% from ₹462.00 (2026-03-30) to ₹912.20 (2026-09-22) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.2%; the stock's usual weekly range 7.0%); ranges 7.3%, 9.4%, 4.1%, 6.8%, 9.9%, 9.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 36.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-12-11) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 14.0% from the peak ₹912.20 (2026-09-22) to the low ₹784.65 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.0% against the Nifty 500's 5.8% over the same weeks: 2.4x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.8 months, 2026-09-22 to 2026-12-15 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹784.65 (2026-10-09) is -4.9% against the first ₹825.00 (2026-09-24) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹867.00 (2026-09-30) is 5.0% below the peak ₹912.20 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹867.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.0% down from the top, 0.6 months from the start (2026-09-22) to the second bottom (2026-10-09) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 11.6 weeks, 2026-09-22 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-12-11); 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-01), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 93 then 91 (first third = 100); -11.1% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 13.9% under its 52-week high (2026-09-11) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +36.4%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -2.1% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-09-01 | Flat base forming for 72 sessions; pivot ₹912.20 is 14.7% above the last close ₹795.00 | no | flat depth, three bottoms, rs in base |
| Base on top of base | 2026-08-11 | Breakout on 2026-09-01 over the pivot ₹874.85 on volume +51.8% vs normal; last close ₹795.00, -9.1% from the pivot — since fallen below the base's last low | no | clear uptrend, short advance, second length, market new lows, consolidation |
| Flat base | 2026-07-06 | Breakout on 2026-08-05 over the pivot ₹706.95 on volume +661.1% vs normal; last close ₹795.00, +12.5% from the pivot | no | clear uptrend, flat length |
| Base on top of base | 2026-06-16 | Breakout on 2026-07-02 over the pivot ₹654.05 on volume +95.3% vs normal; last close ₹795.00, +21.6% from the pivot | no | second length, market new lows, consolidation |
| Cup with handle | 2026-02-04 | Breakout on 2026-06-16 over the pivot ₹606.55 on volume +314.7% vs normal; last close ₹795.00, +31.1% from the pivot | no | rs recovery, rs outperform |
| Ascending base | 2026-03-18 | Breakout on 2026-06-16 over the pivot ₹601.80 on volume +314.7% vs normal; last close ₹795.00, +32.1% from the pivot | no | clear uptrend, three pullbacks, market pullbacks, rs recovery, rs outperform |
| Base on top of base | 2026-04-15 | Breakout on 2026-05-04 over the pivot ₹545.90 on volume +3.7% vs normal; last close ₹795.00, +45.6% from the pivot | no | clear uptrend, second length, market new lows, breakout volume, consolidation, rs recovery, rs outperform |
| Flat base | 2026-03-18 | Breakout on 2026-04-15 over the pivot ₹535.85 on volume -26.9% vs normal; last close ₹795.00, +48.4% from the pivot | no | clear uptrend, flat length, breakout volume, consolidation, rs recovery, rs outperform |
| Ascending base | 2025-01-29 | Breakout on 2026-02-04 over the pivot ₹611.40 on volume +175.3% vs normal; last close ₹795.00, +30.0% from the pivot | no | clear uptrend, prior uptrend, market pullbacks |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
