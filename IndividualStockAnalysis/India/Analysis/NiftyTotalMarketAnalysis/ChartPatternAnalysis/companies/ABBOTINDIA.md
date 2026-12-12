# ABBOTINDIA — Abbott India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 96 sessions; pivot ₹28,635.00 is 2.9% above the last close ₹27,825.00.** Does not qualify — fails clear uptrend, prior uptrend, depth, vs market, second bottom, rs outperform.

![weekly chart with the general market](../charts/ABBOTINDIA.png)

**The market around it.** Its size segment is the Nifty 500. Over the last year: the stock -4.8%, Nifty 500 +2.0%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2010-01-08 (16.9 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.86x the average day of the 10 weeks before them — about the same — week by week 0.90x → 0.98x → 0.50x (mixed), while the price went +4.9%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (9,598 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 8,648 | 0.90x | +2.3% |
| 2026-12-04 | 5 | 9,376 | 0.98x | +2.3% |
| 2026-12-08 (in progress) | 2 | 4,788 | 0.50x | +0.2% |
| **The 3 weeks** | 11 | 8,277 | **0.86x** | **+4.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹27,825.00 | ₹30,000.00 | ₹24,650.00 | 7.2% | ₹26,521.50 | ₹26,697.17 | 8,965 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹28,940.00 | 2026-07-22 | ₹28,940.00 |
| 1st bottom | 2026-07-31 | ₹27,430.00 |
| middle of the W | 2026-08-13 | ₹28,635.00 |
| 2nd bottom -5.6% | 2026-08-21 | ₹25,905.00 |
| Pivot | 2026-08-13 | ₹28,635.00 |
| Last close | 2026-12-08 | ₹27,825.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 18.0% under the year's high ₹35,310.00 (2025-07-30) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 15.1% from ₹25,150.00 (2026-04-24) to ₹28,940.00 (2026-07-22) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 2.5%; the stock's usual weekly range 4.1%); ranges 6.8%, 3.8%, 4.8%, 6.6%, 5.8%, 1.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 43.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 1 such down week(s) (2026-08-21) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 10.5% from the peak ₹28,940.00 (2026-07-22) to the low ₹25,905.00 | ❌ **fail** |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 10.5% against the Nifty 500's 1.8% over the same weeks: 6.0x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 4.6 months, 2026-07-22 to 2026-12-08 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹25,905.00 (2026-08-21) is -5.6% against the first ₹27,430.00 (2026-07-31) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹28,635.00 (2026-08-13) is 1.1% below the peak ₹28,940.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹28,635.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 10.5% down from the top, 1.0 months from the start (2026-07-22) to the second bottom (2026-08-21) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 19.2 weeks, 2026-07-22 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-08-21), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 102 then 98 (first third = 100); -6.3% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 9.1% under its 52-week high (2026-03-13) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +7.9%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -2.1% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-22 | Second base forming for 96 sessions; pivot ₹28,940.00 is 4.0% above the last close ₹27,825.00 (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, rs outperform |
| Base on top of base | 2026-11-04 | Breakout on 2026-12-03 over the pivot ₹27,930.00 on volume +82.7% vs normal; last close ₹27,825.00, -0.4% from the pivot | no | clear uptrend, prior uptrend, market new lows, rs outperform |
| Double bottom | 2026-09-29 | Breakout on 2026-11-04 over the pivot ₹26,550.00 on volume +194.9% vs normal; last close ₹27,825.00, +4.8% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, base length, rs in base |
| Double bottom | 2025-12-31 | Breakout on 2026-07-21 over the pivot ₹28,490.00 on volume +37.5% vs normal; last close ₹27,825.00, -2.3% from the pivot | no | clear uptrend, prior uptrend, base length, breakout volume, three bottoms, rs recovery |
| Base on top of base | 2026-05-11 | Breakout on 2026-07-21 over the pivot ₹28,345.00 on volume +37.5% vs normal; last close ₹27,825.00, -1.8% from the pivot | no | clear uptrend, prior uptrend, market new lows, breakout volume, rs recovery |
| Double bottom | 2026-05-18 | Breakout on 2026-07-06 over the pivot ₹26,770.00 on volume +96.5% vs normal; last close ₹27,825.00, +3.9% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, base length, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-03-05 | Breakout on 2026-05-06 over the pivot ₹26,150.00 on volume +72.1% vs normal; last close ₹27,825.00, +6.4% from the pivot | no | clear uptrend, prior uptrend, depth, base length, upper half, above 10wk, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
