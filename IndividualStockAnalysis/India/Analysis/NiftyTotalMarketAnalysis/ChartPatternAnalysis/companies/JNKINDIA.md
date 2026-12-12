# JNKINDIA — JNK INDIA LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 101 sessions; pivot ₹478.25 is 42.5% above the last close ₹335.55.** Does not qualify — fails vs market, second bottom, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/JNKINDIA.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,116). It ranks 1,116 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +38.2%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2024-04-30 (2.6 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.62x the average day of the 10 weeks before them — lighter — week by week 0.74x → 0.55x → 0.53x (falling), while the price went +1.5%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (139,134 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 103,229 | 0.74x | +5.4% |
| 2026-12-04 | 5 | 76,305 | 0.55x | -2.1% |
| 2026-12-08 (in progress) | 2 | 74,379 | 0.53x | -1.6% |
| **The 3 weeks** | 11 | 85,746 | **0.62x** | **+1.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹335.55 | ₹558.00 | ₹200.92 | 39.9% | ₹369.18 | ₹420.38 | 126,723 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹558.00 | 2026-07-15 | ₹558.00 |
| 1st bottom | 2026-08-13 | ₹380.35 |
| middle of the W | 2026-08-17 | ₹478.25 |
| 2nd bottom -5.3% | 2026-10-26 | ₹360.15 |
| Pivot | 2026-08-17 | ₹478.25 |
| Last close | 2026-12-08 | ₹335.55 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 177.7% from ₹200.92 (2026-01-28) to ₹558.00 (2026-07-15) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 6.6%; the stock's usual weekly range 11.0%); ranges 18.1%, 5.1%, 12.8%, 8.1%, 6.9%, 4.2% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 14.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 35.5% from the peak ₹558.00 (2026-07-15) to the low ₹360.15 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 35.5% against the Nifty 500's 10.0% over the same weeks: 3.6x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 4.8 months, 2026-07-15 to 2026-12-08 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹360.15 (2026-10-26) is -5.3% against the first ₹380.35 (2026-08-13) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹478.25 (2026-08-17) is 14.3% below the peak ₹558.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹478.25 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 35.5% down from the top, 3.4 months from the start (2026-07-15) to the second bottom (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 20.2 weeks, 2026-07-15 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-08-07), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 78 (first third = 100); -32.4% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 38.5% over 23 weeks (2026-06-12 → 2026-11-20) and has improved for 3 weeks since; still 38.1% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -19.8%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -19.6% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-29 | Right side of the W forming for 48 sessions; pivot ₹424.80 is 26.6% above the last close ₹335.55 | no | clear uptrend, vs market, base length, rs in base, rs recovery, rs outperform |
| High tight flag | 2026-06-15 | Breakout on 2026-07-15 over the pivot ₹536.90 on volume -19.7% vs normal; last close ₹335.55, -37.5% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | pole gain, pole weeks, breakout volume |
| Double bottom | 2025-10-07 | Breakout on 2026-04-13 over the pivot ₹288.40 on volume +43.4% vs normal; last close ₹335.55, +16.3% from the pivot | no | clear uptrend, prior uptrend, vs market, second bottom, middle, handle length, upper half, above 10wk, no wedge, handle drop, rs recovery, rs outperform |
| Double bottom | 2026-02-10 | Breakout on 2026-04-06 over the pivot ₹250.00 on volume +1.1% vs normal; last close ₹335.55, +34.2% from the pivot | no | clear uptrend, base length, second bottom, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
