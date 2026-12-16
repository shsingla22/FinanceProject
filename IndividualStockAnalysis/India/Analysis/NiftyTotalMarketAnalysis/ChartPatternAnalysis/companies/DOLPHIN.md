# DOLPHIN — DOLPHIN OFF ENT (IND) L

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 57 sessions; pivot ₹694.90 is 29.9% above the last close ₹534.85.** Does not qualify — fails vs market, base length, second bottom, rs in base, rs recovery.

![weekly chart with the general market](../charts/DOLPHIN.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,055). It ranks 1,055 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +60.7%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2023-08-21 (3.3 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.64x the average day of the 10 weeks before them — lighter — week by week 0.78x → 0.59x → 0.38x (falling), while the price went -11.8%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (34,420 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 26,990 | 0.78x | +6.3% |
| 2026-12-11 | 5 | 20,460 | 0.59x | -11.1% |
| 2026-12-15 (in progress) | 2 | 13,189 | 0.38x | -6.8% |
| **The 3 weeks** | 12 | 21,969 | **0.64x** | **-11.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹534.85 | ₹749.50 | ₹322.00 | 28.6% | ₹611.38 | ₹536.54 | 23,501 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹749.50 | 2026-09-23 | ₹749.50 |
| 1st bottom | 2026-10-23 | ₹547.95 |
| middle of the W | 2026-11-11 | ₹694.90 |
| 2nd bottom -4.1% | 2026-12-15 | ₹525.50 |
| Pivot | 2026-11-11 | ₹694.90 |
| Last close | 2026-12-15 | ₹534.85 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 132.8% from ₹322.00 (2025-12-10) to ₹749.50 (2026-09-23) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 1 (range ≤ 6.4%; the stock's usual weekly range 10.7%); ranges 10.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 18.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 29.9% from the peak ₹749.50 (2026-09-23) to the low ₹525.50 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 29.9% against the Nifty 500's 6.6% over the same weeks: 4.5x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.7 months, 2026-09-23 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹525.50 (2026-12-15) is -4.1% against the first ₹547.95 (2026-10-23) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹694.90 (2026-11-11) is 7.3% below the peak ₹749.50 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹694.90 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 29.9% down from the top, 2.7 months from the start (2026-09-23) to the second bottom (2026-12-15) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 11.4 weeks, 2026-09-23 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23, 2026-12-11), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 85 (first third = 100); -27.3% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 27.3% over 12 weeks (2026-09-25 → 2026-12-15) and has improved for 0 weeks since; still 27.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +37.0%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -21.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-03-09 | Breakout on 2026-08-12 over the pivot ₹445.00 on volume +3816.7% vs normal; last close ₹534.85, +20.2% from the pivot | no | vs market, rs in base, rs recovery |
| Flat base | 2026-04-07 | Breakout on 2026-08-12 over the pivot ₹446.45 on volume +3816.7% vs normal; last close ₹534.85, +19.8% from the pivot | no | clear uptrend, flat depth, rs recovery |
| Double bottom | 2026-01-16 | Breakout on 2026-03-09 over the pivot ₹474.00 on volume +153.9% vs normal; last close ₹534.85, +12.8% from the pivot | no | clear uptrend, vs market, base length, upper half, above 10wk, no wedge, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
