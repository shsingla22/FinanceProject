# MARKSANS — Marksans Pharma Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 56 sessions; pivot ₹328.70 is 16.3% above the last close ₹282.55.** Does not qualify — fails vs market, base length, second bottom, rs in base, rs recovery.

![weekly chart with the general market](../charts/MARKSANS.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +48.6%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2002-01-21 (24.9 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.62x the average day of the 10 weeks before them — lighter — week by week 0.55x → 0.69x → 0.62x (mixed), while the price went +2.3%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,721,452 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 954,741 | 0.55x | +2.1% |
| 2026-12-11 | 5 | 1,180,810 | 0.69x | +2.6% |
| 2026-12-15 (in progress) | 2 | 1,068,671 | 0.62x | -2.3% |
| **The 3 weeks** | 12 | 1,067,925 | **0.62x** | **+2.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹282.55 | ₹350.95 | ₹155.00 | 19.5% | ₹294.76 | ₹290.32 | 1,355,312 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹350.95 | 2026-09-24 | ₹350.95 |
| 1st bottom | 2026-10-23 | ₹282.70 |
| middle of the W | 2026-11-13 | ₹328.70 |
| 2nd bottom -4.4% | 2026-11-30 | ₹270.30 |
| Pivot | 2026-11-13 | ₹328.70 |
| Last close | 2026-12-15 | ₹282.55 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 126.4% from ₹155.00 (2026-03-30) to ₹350.95 (2026-09-24) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 4.7%; the stock's usual weekly range 7.9%); ranges 6.3%, 8.7%, 5.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 29.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 23.0% from the peak ₹350.95 (2026-09-24) to the low ₹270.30 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 23.0% against the Nifty 500's 5.2% over the same weeks: 4.4x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.7 months, 2026-09-24 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹270.30 (2026-11-30) is -4.4% against the first ₹282.70 (2026-10-23) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹328.70 (2026-11-13) is 6.3% below the peak ₹350.95 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹328.70 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 23.0% down from the top, 2.2 months from the start (2026-09-24) to the second bottom (2026-11-30) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 11.2 weeks, 2026-09-24 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23, 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 92 then 82 (first third = 100); -21.7% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 22.6% over 9 weeks (2026-09-25 → 2026-11-27) and has improved for 3 weeks since; still 21.7% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +13.1%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -9.7% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-14 | Second base forming for 84 sessions; pivot ₹350.95 is 24.2% above the last close ₹282.55 | no | short advance, three bottoms, rs in base, rs recovery |
| Flat base | 2026-05-27 | Breakout on 2026-08-12 over the pivot ₹281.60 on volume +2183.4% vs normal; last close ₹282.55, +0.3% from the pivot | no | flat depth |
| Cup with handle | 2026-07-09 | Breakout on 2026-08-04 over the pivot ₹265.50 on volume -60.0% vs normal; last close ₹282.55, +6.4% from the pivot | no | vs market, rounded, base length, shakeout, upper half, above 10wk, breakout volume, consolidation |
| Flat base | 2026-02-10 | Breakout on 2026-04-23 over the pivot ₹191.74 on volume +533.9% vs normal; last close ₹282.55, +47.4% from the pivot | no | clear uptrend, prior uptrend, flat depth, rs recovery |
| Double bottom | 2026-02-10 | Breakout on 2026-04-10 over the pivot ₹178.00 on volume -33.2% vs normal; last close ₹282.55, +58.7% from the pivot | no | clear uptrend, prior uptrend, base length, second bottom, breakout volume, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
