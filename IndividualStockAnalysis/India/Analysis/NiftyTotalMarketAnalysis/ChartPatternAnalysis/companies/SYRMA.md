# SYRMA — Syrma SGS Technology Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 51 sessions; pivot ₹1,686.00 is 4.8% above the last close ₹1,608.80.** Does not qualify — fails vs market, base length, rs in base, rs recovery.

![weekly chart with the general market](../charts/SYRMA.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +112.4%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2022-08-26 (4.3 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.81x the average day of the 10 weeks before them — about the same — week by week 0.82x → 0.92x → 0.53x (mixed), while the price went +7.1%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,576,388 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 1,287,834 | 0.82x | +7.1% |
| 2026-12-11 | 5 | 1,449,638 | 0.92x | +1.8% |
| 2026-12-15 (in progress) | 2 | 839,694 | 0.53x | -1.8% |
| **The 3 weeks** | 12 | 1,280,562 | **0.81x** | **+7.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,608.80 | ₹1,822.60 | ₹634.50 | 11.7% | ₹1,554.43 | ₹1,483.08 | 1,410,837 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,822.60 | 2026-10-01 | ₹1,822.60 |
| 1st bottom | 2026-10-23 | ₹1,399.90 |
| middle of the W | 2026-10-30 | ₹1,686.00 |
| 2nd bottom +0.3% | 2026-11-06 | ₹1,404.10 |
| Pivot | 2026-10-30 | ₹1,686.00 |
| Last close | 2026-12-15 | ₹1,608.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 187.2% from ₹634.50 (2026-01-21) to ₹1,822.60 (2026-10-01) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.9%; the stock's usual weekly range 8.2%); ranges 5.9%, 7.2%, 7.0%, 7.9%, 9.0%, 5.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 77.8% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-11-08) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 23.2% from the peak ₹1,822.60 (2026-10-01) to the low ₹1,399.90 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 23.2% against the Nifty 500's 3.8% over the same weeks: 6.1x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.5 months, 2026-10-01 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹1,404.10 (2026-11-06) is +0.3% against the first ₹1,399.90 (2026-10-23) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹1,686.00 (2026-10-30) is 7.5% below the peak ₹1,822.60 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹1,686.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 23.2% down from the top, 1.2 months from the start (2026-10-01) to the second bottom (2026-11-06) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 10.2 weeks, 2026-10-01 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 89 then 89 (first third = 100); -15.4% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 20.3% over 7 weeks (2026-10-09 → 2026-11-27) and has improved for 3 weeks since; still 15.5% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +23.6%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +3.8% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-09-18 | Second base forming for 60 sessions; pivot ₹1,822.60 is 13.3% above the last close ₹1,608.80 | no | three bottoms, rs in base, rs recovery |
| Base on top of base | 2026-06-25 | Breakout on 2026-09-07 over the pivot ₹1,543.00 on volume +935.5% vs normal; last close ₹1,608.80, +4.3% from the pivot (the same base also meets the base on top of base and flat base rules) | no | short advance, market new lows |
| Double bottom | 2026-06-25 | Breakout on 2026-08-10 over the pivot ₹1,468.00 on volume +159.9% vs normal; last close ₹1,608.80, +9.6% from the pivot | no | vs market, base length, second bottom, shakeout, upper half, no wedge, consolidation |
| Flat base | 2026-05-12 | Breakout on 2026-06-03 over the pivot ₹1,188.00 on volume +18.4% vs normal; last close ₹1,608.80, +35.4% from the pivot | no | flat length, flat depth, breakout volume, consolidation |
| Base on top of base | 2026-04-16 | Breakout on 2026-05-05 over the pivot ₹1,032.00 on volume +101.1% vs normal; last close ₹1,608.80, +55.9% from the pivot | no | second length, market new lows, consolidation |
| Base on top of base | 2026-02-06 | Breakout on 2026-04-15 over the pivot ₹895.00 on volume +6.9% vs normal; last close ₹1,608.80, +79.8% from the pivot | no | clear uptrend, breakout volume |
| Cup with handle | 2026-02-09 | Breakout on 2026-04-08 over the pivot ₹841.45 on volume -32.6% vs normal; last close ₹1,608.80, +91.2% from the pivot | no | vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume |
| Flat base | 2026-01-05 | Breakout on 2026-01-30 over the pivot ₹760.00 on volume +1119.5% vs normal; last close ₹1,608.80, +111.7% from the pivot | no | clear uptrend, flat length, flat depth, sideways, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
