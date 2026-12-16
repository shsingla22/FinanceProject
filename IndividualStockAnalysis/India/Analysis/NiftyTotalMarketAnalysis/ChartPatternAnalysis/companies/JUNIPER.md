# JUNIPER — JUNIPER HOTELS LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 208 sessions; pivot ₹233.99 is 12.8% above the last close ₹207.52.** Does not qualify — fails clear uptrend, base length, second bottom, heavy selling, rs recovery, rs outperform.

![weekly chart with the general market](../charts/JUNIPER.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 854). It ranks 854 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -9.0%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2024-02-28 (2.8 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 4.71x the average day of the 10 weeks before them — heavier — week by week 0.36x → 1.48x → 23.67x (rising), while the price went +5.7%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (136,071 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 49,061 | 0.36x | -0.8% |
| 2026-12-11 | 5 | 200,952 | 1.48x | +1.8% |
| 2026-12-15 (in progress) | 2 | 3,220,703 | 23.67x | +4.6% |
| **The 3 weeks** | 12 | 640,956 | **4.71x** | **+5.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹207.52 | ₹275.00 | ₹188.50 | 24.5% | ₹201.12 | ₹203.59 | 260,007 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹275.00 | 2026-02-11 | ₹275.00 |
| 1st bottom | 2026-03-30 | ₹188.50 |
| middle of the W | 2026-09-10 | ₹233.99 |
| 2nd bottom +1.1% | 2026-10-23 | ₹190.60 |
| Pivot | 2026-09-10 | ₹233.99 |
| Last close | 2026-12-15 | ₹207.52 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 20.4% under the year's high ₹345.55 (2025-05-28) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 33.7% from ₹205.75 (2026-01-29) to ₹275.00 (2026-02-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 4 tight week(s) of the last 6 (range ≤ 4.9%; the stock's usual weekly range 8.2%); ranges 4.8%, 4.4%, 3.8%, 3.1%, 5.7%, 8.0% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-31) traded 25.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-06-05, 2026-08-21, 2026-12-11, 2026-12-15); 3 such down week(s) (2026-07-24, 2026-08-07, 2026-08-14) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 31.5% from the peak ₹275.00 (2026-02-11) to the low ₹188.50 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 31.5% against the Nifty 500's 13.7% over the same weeks: 2.3x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 10.1 months, 2026-02-11 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹190.60 (2026-10-23) is +1.1% against the first ₹188.50 (2026-03-30) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹233.99 (2026-09-10) is 14.9% below the peak ₹275.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹233.99 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 31.5% down from the top, 8.3 months from the start (2026-02-11) to the second bottom (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 41.6 weeks, 2026-02-11 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 5 down week(s) on 2x+ the 10-week average volume (2026-03-13, 2026-07-24, 2026-08-07, 2026-08-14); 2 up week(s) on such volume | ❌ **fail** |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-03-06), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 92 then 96 (first third = 100); -17.9% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 25.7% over 49 weeks (2025-12-26 → 2026-12-04) and has improved for 2 weeks since; still 21.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +3.6%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -3.3% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-10 | Right side of the W forming for 65 sessions; pivot ₹223.99 is 7.9% above the last close ₹207.52 | no | clear uptrend, prior uptrend, depth, vs market, handle length, upper half, above 10wk, handle drop, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-10-19 | Right side of the W forming for 40 sessions; pivot ₹217.90 is 5.0% above the last close ₹207.52 | no | clear uptrend, prior uptrend, vs market, base length, second bottom, rs recovery, rs outperform |
| Base on top of base | 2026-09-10 | Second base forming for 65 sessions; pivot ₹233.99 is 12.8% above the last close ₹207.52 (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-08-06 | Breakout on 2026-09-10 over the pivot ₹224.49 on volume +295.6% vs normal; last close ₹207.52, -7.6% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, rounded, base length, rs recovery, rs outperform |
| Flat base | 2026-04-15 | Breakout on 2026-09-10 over the pivot ₹224.49 on volume +295.6% vs normal; last close ₹207.52, -7.6% from the pivot | no | clear uptrend, prior uptrend, flat depth, heavy selling, rs recovery, rs outperform |
| Double bottom | 2026-04-15 | Breakout on 2026-09-03 over the pivot ₹215.90 on volume -19.5% vs normal; last close ₹207.52, -3.9% from the pivot (another base of the same kind, from 2026-06-05, broke out the same day) | no | clear uptrend, prior uptrend, vs market, breakout volume, heavy selling, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
