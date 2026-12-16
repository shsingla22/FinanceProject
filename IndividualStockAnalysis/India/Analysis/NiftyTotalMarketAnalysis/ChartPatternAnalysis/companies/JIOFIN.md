# JIOFIN — Jio Financial Services Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 24 sessions; pivot ₹230.00 is 8.3% above the last close ₹212.45.** Does not qualify — fails clear uptrend, prior uptrend, depth, vs market, base length, second bottom, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/JIOFIN.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -27.5%, Nifty 500 +2.9%, Nifty 100 +1.6%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2023-08-21 (3.3 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.65x the average day of the 10 weeks before them — lighter — week by week 0.71x → 0.66x → 0.49x (falling), while the price went -4.6%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (14,355,768 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 10,171,754 | 0.71x | -2.7% |
| 2026-12-11 | 5 | 9,524,206 | 0.66x | -1.6% |
| 2026-12-15 (in progress) | 2 | 6,984,676 | 0.49x | -0.3% |
| **The 3 weeks** | 12 | 9,370,762 | **0.65x** | **-4.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹212.45 | ₹306.00 | ₹202.51 | 30.6% | ₹217.29 | ₹230.85 | 13,200,274 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹233.87 | 2026-11-11 | ₹233.87 |
| 1st bottom | 2026-11-23 | ₹219.32 |
| middle of the W | 2026-11-26 | ₹230.00 |
| 2nd bottom -4.2% | 2026-12-11 | ₹210.01 |
| Pivot | 2026-11-26 | ₹230.00 |
| Last close | 2026-12-15 | ₹212.45 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 26.2% under the year's high ₹316.85 (2025-11-17) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 15.5% from ₹202.51 (2026-10-23) to ₹233.87 (2026-11-11) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 2.8%; the stock's usual weekly range 4.6%); ranges 4.2%, 2.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 30.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 10.2% from the peak ₹233.87 (2026-11-11) to the low ₹210.01 | ❌ **fail** |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 10.2% against the Nifty 500's 1.4% over the same weeks: 7.2x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.1 months, 2026-11-11 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹210.01 (2026-12-11) is -4.2% against the first ₹219.32 (2026-11-23) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹230.00 (2026-11-26) is 1.7% below the peak ₹233.87 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹230.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 10.2% down from the top, 1.0 months from the start (2026-11-11) to the second bottom (2026-12-11) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.8 weeks, 2026-11-11 to 2026-12-15 — a square box (4–7 weeks, 10.2% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-12-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 93 (first third = 100); -8.4% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 29.9% over 50 weeks (2026-01-02 → 2026-12-15) and has improved for 0 weeks since; still 29.9% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -11.3%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -10.3% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-11 | Flat base forming for 24 sessions; pivot ₹233.87 is 10.1% above the last close ₹212.45 | no | clear uptrend, prior uptrend, flat length, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-04-29 | Breakout on 2026-07-30 over the pivot ₹245.15 on volume +6.8% vs normal; last close ₹212.45, -13.3% from the pivot | no | clear uptrend, prior uptrend, depth, breakout volume, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
