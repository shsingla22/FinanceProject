# SAPPHIRE — Sapphire Foods India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 24 sessions; pivot ₹214.78 is 1.7% above the last close ₹211.22.** Does not qualify — fails clear uptrend, depth, vs market, base length.

![weekly chart with the general market](../charts/SAPPHIRE.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -10.8%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2021-11-18 (5.1 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings). It made its 52-week low ₹139.91 on 2026-04-02, with the Nifty 500 in a correction, and is +51.0% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.65x the average day of the 10 weeks before them — lighter — week by week 0.51x → 0.81x → 0.60x (mixed), while the price went +3.6%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (684,244 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 346,722 | 0.51x | -0.1% |
| 2026-12-11 | 5 | 554,938 | 0.81x | +4.0% |
| 2026-12-15 (in progress) | 2 | 410,286 | 0.60x | -0.3% |
| **The 3 weeks** | 12 | 444,072 | **0.65x** | **+3.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹211.22 | ₹265.40 | ₹139.91 | 20.4% | ₹203.90 | ₹203.59 | 526,987 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹221.42 | 2026-11-11 | ₹221.42 |
| 1st bottom | 2026-11-19 | ₹196.00 |
| middle of the W | 2026-12-02 | ₹214.78 |
| 2nd bottom +0.7% | 2026-12-04 | ₹197.41 |
| Pivot | 2026-12-02 | ₹214.78 |
| Last close | 2026-12-15 | ₹211.22 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 23.1% under the year's high ₹287.95 (2025-11-04) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 58.3% from ₹139.91 (2026-04-02) to ₹221.42 (2026-11-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 5.2%; the stock's usual weekly range 8.7%); ranges 8.5%, 10.0%, 4.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-20) traded 64.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 11.5% from the peak ₹221.42 (2026-11-11) to the low ₹196.00 | ❌ **fail** |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 11.5% against the Nifty 500's 1.0% over the same weeks: 11.6x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.1 months, 2026-11-11 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹197.41 (2026-12-04) is +0.7% against the first ₹196.00 (2026-11-19) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹214.78 (2026-12-02) is 3.0% below the peak ₹221.42 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹214.78 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 11.5% down from the top, 0.8 months from the start (2026-11-11) to the second bottom (2026-12-04) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.8 weeks, 2026-11-11 to 2026-12-15 — a square box (4–7 weeks, 11.5% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 102 (first third = 100); -2.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 30.6% over 14 weeks (2025-12-26 → 2026-04-02) and has improved for 37 weeks since; still 17.6% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +21.8%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -1.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-20 | Second base forming for 80 sessions; pivot ₹258.78 is 22.5% above the last close ₹211.22 | no | clear uptrend, short advance, rs in base |
| Ascending base | 2026-11-11 | Ascending base forming for 24 sessions; pivot ₹221.42 is 4.8% above the last close ₹211.22 (the same base also meets the flat base rules) | no | clear uptrend, three pullbacks, market pullbacks |
| Saucer with handle | 2026-01-01 | Breakout on 2026-08-20 over the pivot ₹240.27 on volume -7.5% vs normal; last close ₹211.22, -12.1% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, saucer shallow, vs market, breakout volume, rs recovery |
| Base on top of base | 2026-06-22 | Breakout on 2026-08-07 over the pivot ₹205.10 on volume +1004.6% vs normal; last close ₹211.22, +3.0% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows, rs recovery |
| Ascending base | 2026-06-04 | Breakout on 2026-08-05 over the pivot ₹199.00 on volume +726.6% vs normal; last close ₹211.22, +6.1% from the pivot | no | clear uptrend, three pullbacks, market pullbacks, rs recovery |
| Double bottom | 2026-06-22 | Breakout on 2026-07-29 over the pivot ₹190.00 on volume +73.2% vs normal; last close ₹211.22, +11.2% from the pivot | no | clear uptrend, depth, vs market, base length, rs recovery, rs outperform |
| Flat base | 2026-05-26 | Breakout on 2026-06-19 over the pivot ₹187.06 on volume -47.7% vs normal; last close ₹211.22, +12.9% from the pivot | no | clear uptrend, flat length, breakout volume, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
