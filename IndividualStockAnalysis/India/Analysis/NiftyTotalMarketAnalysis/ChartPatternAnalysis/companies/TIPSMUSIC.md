# TIPSMUSIC — Tips Music Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 20 sessions; pivot ₹825.00 is 5.8% above the last close ₹779.90.** Does not qualify — fails depth, vs market, base length, second bottom, rs in base.

![weekly chart with the general market](../charts/TIPSMUSIC.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +46.0%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2000-11-10 (26.1 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 2.11x the average day of the 10 weeks before them — heavier — week by week 0.46x → 0.36x → 10.61x (mixed), while the price went +0.3%: **heavier volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (631,093 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 288,603 | 0.46x | +4.5% |
| 2026-12-11 | 5 | 224,808 | 0.36x | -5.8% |
| 2026-12-15 (in progress) | 2 | 6,696,714 | 10.61x | +1.9% |
| **The 3 weeks** | 12 | 1,330,040 | **2.11x** | **+0.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹779.90 | ₹849.90 | ₹481.15 | 8.2% | ₹779.85 | ₹701.65 | 868,484 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹834.50 | 2026-11-17 | ₹834.50 |
| 1st bottom | 2026-11-26 | ₹743.80 |
| middle of the W | 2026-12-07 | ₹825.00 |
| 2nd bottom +2.2% | 2026-12-11 | ₹760.15 |
| Pivot | 2026-12-07 | ₹825.00 |
| Last close | 2026-12-15 | ₹779.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 73.4% from ₹481.15 (2026-03-30) to ₹834.50 (2026-11-17) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 4.6%; the stock's usual weekly range 7.7%); ranges 8.5%, 9.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-11) traded 76.3% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-15); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 10.9% from the peak ₹834.50 (2026-11-17) to the low ₹743.80 | ❌ **fail** |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 10.9% against the Nifty 500's 1.4% over the same weeks: 7.7x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 0.9 months, 2026-11-17 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹760.15 (2026-12-11) is +2.2% against the first ₹743.80 (2026-11-26) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹825.00 (2026-12-07) is 1.1% below the peak ₹834.50 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹825.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 10.9% down from the top, 0.8 months from the start (2026-11-17) to the second bottom (2026-12-11) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.0 weeks, 2026-11-17 to 2026-12-15 — a square box (4–7 weeks, 10.9% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 98 (first third = 100); -3.9% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 9.8% under its 52-week high (2026-10-30) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +21.8%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -4.5% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-17 | Flat base forming for 20 sessions; pivot ₹849.90 is 9.0% above the last close ₹779.90 | no | flat length, rs in base |
| Base on top of base | 2026-10-28 | Breakout on 2026-11-13 over the pivot ₹808.80 on volume +81.0% vs normal; last close ₹779.90, -3.6% from the pivot | no | second length, market new lows, consolidation, rs in base |
| Double bottom | 2026-07-20 | Breakout on 2026-10-16 over the pivot ₹722.55 on volume +1363.8% vs normal; last close ₹779.90, +7.9% from the pivot | no | vs market, second bottom |
| Base on top of base | 2026-04-24 | Breakout on 2026-10-16 over the pivot ₹741.00 on volume +1363.8% vs normal; last close ₹779.90, +5.2% from the pivot (the same base also meets the base on top of base and flat base rules) | no | clear uptrend, prior uptrend, short advance, three bottoms |
| Double bottom | 2026-04-24 | Breakout on 2026-05-22 over the pivot ₹669.80 on volume -56.1% vs normal; last close ₹779.90, +16.4% from the pivot | no | clear uptrend, depth, vs market, base length, second bottom, breakout volume, consolidation |
| Double bottom | 2025-09-29 | Breakout on 2026-04-21 over the pivot ₹595.00 on volume +72.8% vs normal; last close ₹779.90, +31.1% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, heavy selling |
| Base on top of base | 2026-02-10 | Breakout on 2026-04-21 over the pivot ₹595.00 on volume +72.8% vs normal; last close ₹779.90, +31.1% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top |
| Cup with handle | 2026-02-17 | Breakout on 2026-04-16 over the pivot ₹558.80 on volume +5.2% vs normal; last close ₹779.90, +39.6% from the pivot | no | clear uptrend, prior uptrend, base length, upper half, above 10wk, breakout volume, rs recovery |
| Double bottom | 2025-12-02 | Breakout on 2026-02-10 over the pivot ₹559.85 on volume -71.8% vs normal; last close ₹779.90, +39.3% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, breakout volume, three bottoms, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
