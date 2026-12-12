# SHILPAMED — Shilpa Medicare Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 46 sessions; pivot ₹1,025.00 is 11.5% above the last close ₹919.20.** Does not qualify — fails vs market, base length, rs in base, rs recovery.

![weekly chart with the general market](../charts/SHILPAMED.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +170.5%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2009-12-03 (17.0 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.82x the average day of the 10 weeks before them — about the same — week by week 0.85x → 0.79x → 0.82x (mixed), while the price went +8.2%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (924,895 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 788,870 | 0.85x | -0.3% |
| 2026-12-04 | 5 | 734,618 | 0.79x | +7.9% |
| 2026-12-08 (in progress) | 2 | 754,010 | 0.82x | +0.6% |
| **The 3 weeks** | 11 | 757,872 | **0.82x** | **+8.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹919.20 | ₹1,095.00 | ₹259.50 | 16.1% | ₹925.24 | ₹794.92 | 866,675 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,095.00 | 2026-10-01 | ₹1,095.00 |
| 1st bottom | 2026-10-22 | ₹820.40 |
| middle of the W | 2026-11-13 | ₹1,025.00 |
| 2nd bottom +0.1% | 2026-11-27 | ₹821.45 |
| Pivot | 2026-11-13 | ₹1,025.00 |
| Last close | 2026-12-08 | ₹919.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 322.0% from ₹259.50 (2026-01-27) to ₹1,095.00 (2026-10-01) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 5.4%; the stock's usual weekly range 9.0%); ranges 7.6%, 8.5%, 6.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 77.7% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 25.1% from the peak ₹1,095.00 (2026-10-01) to the low ₹820.40 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 25.1% against the Nifty 500's 2.6% over the same weeks: 9.5x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.2 months, 2026-10-01 to 2026-12-08 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹821.45 (2026-11-27) is +0.1% against the first ₹820.40 (2026-10-22) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹1,025.00 (2026-11-13) is 6.4% below the peak ₹1,095.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹1,025.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 25.1% down from the top, 1.9 months from the start (2026-10-01) to the second bottom (2026-11-27) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 9.2 weeks, 2026-10-01 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 91 then 83 (first third = 100); -22.3% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 27.6% over 7 weeks (2026-10-01 → 2026-11-20) and has improved for 3 weeks since; still 22.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +72.6%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -13.3% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-13 | Flat base forming for 17 sessions; pivot ₹1,025.00 is 11.5% above the last close ₹919.20 | no | flat length, flat depth, consolidation, rs recovery |
| Cup with handle | 2026-10-01 | Breakout on 2026-11-12 over the pivot ₹979.80 on volume -4.8% vs normal; last close ₹919.20, -6.2% from the pivot | no | vs market, rounded, base length, upper half, above 10wk, no wedge, breakout volume, consolidation, rs in base, rs recovery |
| Flat base | 2026-07-14 | Breakout on 2026-08-05 over the pivot ₹655.75 on volume +1407.0% vs normal; last close ₹919.20, +40.2% from the pivot | no | flat length, consolidation |
| Base on top of base | 2026-05-15 | Breakout on 2026-06-05 over the pivot ₹532.20 on volume +58.4% vs normal; last close ₹919.20, +72.7% from the pivot | no | second length, market new lows, consolidation |
| Saucer with handle | 2025-08-14 | Breakout on 2026-05-06 over the pivot ₹436.40 on volume +51.7% vs normal; last close ₹919.20, +110.6% from the pivot | no | saucer shallow, rounded, vs market, rs recovery |
| Base on top of base | 2026-04-09 | Breakout on 2026-05-06 over the pivot ₹436.40 on volume +51.7% vs normal; last close ₹919.20, +110.6% from the pivot | no | clear uptrend, short advance, second length, market new lows, consolidation, rs recovery |
| Flat base | 2026-02-09 | Breakout on 2026-04-01 over the pivot ₹365.00 on volume -4.1% vs normal; last close ₹919.20, +151.8% from the pivot | no | clear uptrend, flat depth, breakout volume, rs recovery, rs outperform |
| Double bottom | 2026-02-09 | Breakout on 2026-03-25 over the pivot ₹344.50 on volume +45.6% vs normal; last close ₹919.20, +166.8% from the pivot | no | clear uptrend, depth, base length, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
