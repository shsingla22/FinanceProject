# CSBBANK — CSB Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 162 sessions; pivot ₹376.55 is 28.3% above the last close ₹293.60.** Does not qualify — fails clear uptrend, vs market, base length, heavy selling, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/CSBBANK.png)

**The market around it.** It ranks 779 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -28.9%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2019-12-04 (7.0 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.91x the average day of the 10 weeks before them — about the same — week by week 0.69x → 1.08x → 0.93x (mixed), while the price went -7.2%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (669,022 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 462,054 | 0.69x | -6.2% |
| 2026-12-04 | 5 | 722,229 | 1.08x | +0.4% |
| 2026-12-08 (in progress) | 2 | 620,184 | 0.93x | -1.4% |
| **The 3 weeks** | 11 | 609,067 | **0.91x** | **-7.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹293.60 | ₹574.40 | ₹286.00 | 48.9% | ₹303.01 | ₹327.32 | 485,027 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹417.20 | 2026-04-16 | ₹417.20 |
| 1st bottom | 2026-06-29 | ₹317.35 |
| middle of the W | 2026-07-15 | ₹376.55 |
| 2nd bottom -1.4% | 2026-08-18 | ₹312.95 |
| Pivot | 2026-07-15 | ₹376.55 |
| Last close | 2026-12-08 | ₹293.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 27.4% under the year's high ₹574.40 (2026-01-05) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 45.1% from ₹287.55 (2025-04-07) to ₹417.20 (2026-04-16) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.3%; the stock's usual weekly range 7.2%); ranges 6.1%, 5.5%, 11.4%, 10.2%, 7.2%, 4.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 41.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-18, 2026-12-04); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 25.0% from the peak ₹417.20 (2026-04-16) to the low ₹312.95 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 25.0% against the Nifty 500's 4.7% over the same weeks: 5.3x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 7.8 months, 2026-04-16 to 2026-12-08 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹312.95 (2026-08-18) is -1.4% against the first ₹317.35 (2026-06-29) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹376.55 (2026-07-15) is 9.7% below the peak ₹417.20 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹376.55 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 25.0% down from the top, 4.1 months from the start (2026-04-16) to the second bottom (2026-08-18) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 32.4 weeks, 2026-04-16 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 2 down week(s) on 2x+ the 10-week average volume (2026-05-08, 2026-07-24); 1 up week(s) on such volume | ❌ **fail** |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-06-25, 2026-07-24), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 90 then 83 (first third = 100); -30.9% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 43.9% over 48 weeks (2026-01-09 → 2026-12-08) and has improved for 0 weeks since; still 43.9% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -17.1%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -10.5% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-07-15 | Right side of the W forming for 101 sessions; pivot ₹340.90 is 16.1% above the last close ₹293.60 | no | clear uptrend, prior uptrend, vs market, second bottom, handle length, upper half, above 10wk, handle drop, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-08-27 | Right side of the W forming for 70 sessions; pivot ₹338.30 is 15.2% above the last close ₹293.60 | no | clear uptrend, prior uptrend, vs market, upper half, above 10wk, handle drop, rs in base, rs recovery, rs outperform |
| Ascending base | 2026-09-22 | Ascending base forming for 53 sessions; pivot ₹340.90 is 16.1% above the last close ₹293.60 (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, higher lows, market pullbacks, rs in base, rs recovery, rs outperform |
| Flat base | 2025-11-10 | Breakout on 2025-12-31 over the pivot ₹447.00 on volume +148.6% vs normal; last close ₹293.60, -34.3% from the pivot — since fallen below the base's last low | no | flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
