# APOLLOTYRE — Apollo Tyres Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 207 sessions; pivot ₹467.40 is 12.2% above the last close ₹416.60.** Does not qualify — fails base length, second bottom, rs in base, rs outperform.

![weekly chart with the general market](../charts/APOLLOTYRE.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -19.8%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-05-31 (31.5 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.93x the average day of the 10 weeks before them — about the same — week by week 1.25x → 0.82x → 0.54x (falling), while the price went -0.3%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (966,964 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 1,213,052 | 1.25x | +2.0% |
| 2026-12-04 | 5 | 790,029 | 0.82x | -3.5% |
| 2026-12-08 (in progress) | 2 | 522,984 | 0.54x | +1.3% |
| **The 3 weeks** | 11 | 895,302 | **0.93x** | **-0.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹416.60 | ₹539.20 | ₹365.30 | 22.7% | ₹408.17 | ₹416.60 | 927,473 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹532.00 | 2026-02-05 | ₹532.00 |
| 1st bottom | 2026-05-20 | ₹365.30 |
| middle of the W | 2026-08-24 | ₹467.40 |
| 2nd bottom +2.7% | 2026-10-26 | ₹375.00 |
| Pivot | 2026-08-24 | ₹467.40 |
| Last close | 2026-12-08 | ₹416.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 1.6% under the year's high ₹540.50 (2025-11-14); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 43.4% from ₹370.90 (2025-03-03) to ₹532.00 (2026-02-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.2%; the stock's usual weekly range 5.3%); ranges 12.9%, 5.5%, 5.0%, 6.2%, 6.2%, 2.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-02) traded 32.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-05-29, 2026-06-19, 2026-10-01, 2026-11-08); 3 such down week(s) (2026-05-22, 2026-09-18, 2026-11-20) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 31.3% from the peak ₹532.00 (2026-02-05) to the low ₹365.30 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 31.3% against the Nifty 500's 13.7% over the same weeks: 2.3x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 10.1 months, 2026-02-05 to 2026-12-08 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹375.00 (2026-10-26) is +2.7% against the first ₹365.30 (2026-05-20) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹467.40 (2026-08-24) is 12.1% below the peak ₹532.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹467.40 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 31.3% down from the top, 8.6 months from the start (2026-02-05) to the second bottom (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 41.4 weeks, 2026-02-05 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-05-15); 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-03-13), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 92 (first third = 100); -20.3% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 25.3% over 17 weeks (2026-01-23 → 2026-05-22) and has improved for 29 weeks since; still 22.0% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +8.2%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -1.0% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-24 | Right side of the W forming for 73 sessions; pivot ₹439.80 is 5.6% above the last close ₹416.60 | no | clear uptrend, prior uptrend, vs market, second bottom, upper half, rs in base, rs outperform |
| Flat base | 2026-07-07 | Flat base forming for 107 sessions; pivot ₹467.40 is 12.2% above the last close ₹416.60 | no | clear uptrend, prior uptrend, flat depth, rs in base, rs outperform |
| Base on top of base | 2026-11-25 | Second base forming for 10 sessions; pivot ₹439.80 is 5.6% above the last close ₹416.60 | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs outperform |
| Cup with handle | 2026-10-15 | Breakout on 2026-11-25 over the pivot ₹435.75 on volume +136.9% vs normal; last close ₹416.60, -4.4% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, base length, shakeout, no wedge, rs in base |
| Cup with handle | 2026-04-17 | Breakout on 2026-07-02 over the pivot ₹443.90 on volume +188.2% vs normal; last close ₹416.60, -6.2% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, rounded, base length, no wedge, rs recovery, rs outperform |
| Flat base | 2026-04-17 | Breakout on 2026-07-02 over the pivot ₹449.25 on volume +188.2% vs normal; last close ₹416.60, -7.3% from the pivot | no | clear uptrend, prior uptrend, flat depth, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
