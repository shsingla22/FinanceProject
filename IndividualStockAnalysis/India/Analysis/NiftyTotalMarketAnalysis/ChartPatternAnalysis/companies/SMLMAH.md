# SMLMAH — SML Mahindra Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 52 sessions; pivot ₹5,711.80 is 24.3% above the last close ₹4,596.30.** Does not qualify — fails vs market, base length, second bottom, middle, rs in base, rs recovery.

![weekly chart with the general market](../charts/SMLMAH.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +36.6%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2003-08-29 (23.3 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.71x the average day of the 10 weeks before them — lighter — week by week 0.49x → 0.88x → 0.70x (mixed), while the price went -7.9%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (72,840 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 36,036 | 0.49x | -4.3% |
| 2026-12-04 | 5 | 64,240 | 0.88x | -6.9% |
| 2026-12-08 (in progress) | 2 | 51,014 | 0.70x | +3.4% |
| **The 3 weeks** | 11 | 51,579 | **0.71x** | **-7.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹4,596.30 | ₹6,898.50 | ₹3,344.00 | 33.4% | ₹5,090.77 | ₹4,985.01 | 70,272 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹6,898.50 | 2026-09-23 | ₹6,898.50 |
| 1st bottom | 2026-10-26 | ₹4,580.50 |
| middle of the W | 2026-11-19 | ₹5,711.80 |
| 2nd bottom -4.9% | 2026-12-03 | ₹4,356.20 |
| Pivot | 2026-11-19 | ₹5,711.80 |
| Last close | 2026-12-08 | ₹4,596.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 153.7% from ₹2,719.00 (2025-10-21) to ₹6,898.50 (2026-09-23) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 6.3%; the stock's usual weekly range 10.5%); ranges 11.0%, 3.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 32.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 36.9% from the peak ₹6,898.50 (2026-09-23) to the low ₹4,356.20 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 36.9% against the Nifty 500's 6.6% over the same weeks: 5.6x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.5 months, 2026-09-23 to 2026-12-08 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹4,356.20 (2026-12-03) is -4.9% against the first ₹4,580.50 (2026-10-26) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹5,711.80 (2026-11-19) is 17.2% below the peak ₹6,898.50 | ❌ **fail** |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹5,711.80 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 36.9% down from the top, 2.3 months from the start (2026-09-23) to the second bottom (2026-12-03) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 10.4 weeks, 2026-09-23 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 79 then 69 (first third = 100); -37.3% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 38.8% over 10 weeks (2026-09-25 → 2026-12-04) and has improved for 1 weeks since; still 37.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +23.7%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -12.3% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-07-31 | Breakout on 2026-09-04 over the pivot ₹5,987.90 on volume +138.4% vs normal; last close ₹4,596.30, -23.2% from the pivot — since fallen below the base's last low | no | flat depth |
| Double bottom | 2026-07-31 | Breakout on 2026-09-03 over the pivot ₹5,647.50 on volume +36.9% vs normal; last close ₹4,596.30, -18.6% from the pivot | no | vs market, base length, breakout volume, consolidation |
| Double bottom | 2026-02-18 | Breakout on 2026-07-29 over the pivot ₹4,337.20 on volume +547.7% vs normal; last close ₹4,596.30, +6.0% from the pivot | no | vs market, second bottom, middle, upper half, above 10wk, rs recovery, rs outperform |
| Base on top of base | 2026-06-15 | Breakout on 2026-07-13 over the pivot ₹4,192.00 on volume +82.7% vs normal; last close ₹4,596.30, +9.6% from the pivot | no | clear uptrend, second length, market new lows, consolidation, rs recovery |
| Cup with handle | 2026-04-17 | Breakout on 2026-06-15 over the pivot ₹3,939.80 on volume +146.0% vs normal; last close ₹4,596.30, +16.7% from the pivot | no | clear uptrend, vs market, base length, upper half, above 10wk, rs recovery |
| Cup with handle | 2025-08-25 | Breakout on 2026-02-12 over the pivot ₹4,584.80 on volume +252.8% vs normal; last close ₹4,596.30, +0.3% from the pivot | no | vs market, upper half, above 10wk, handle drop, rs recovery |
| Base on top of base | 2025-12-11 | Breakout on 2025-12-30 over the pivot ₹3,925.00 on volume +108.4% vs normal; last close ₹4,596.30, +17.1% from the pivot | no | clear uptrend, second length, market new lows, consolidation, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
