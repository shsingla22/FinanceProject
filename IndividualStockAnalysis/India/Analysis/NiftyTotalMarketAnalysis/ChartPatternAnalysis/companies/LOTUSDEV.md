# LOTUSDEV — SRI LOTUS DEVELOPERS AND REALTY Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 31 sessions; pivot ₹241.50 is 3.0% above the last close ₹234.51.** Does not qualify — fails vs market, base length, consolidation, rs recovery.

![weekly chart with the general market](../charts/LOTUSDEV.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +48.4%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2025-08-06 (1.4 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"). It made its 52-week low ₹102.20 on 2026-03-30, with the Nifty 500 in a correction, and is +129.5% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.06x the average day of the 10 weeks before them — about the same — week by week 1.00x → 1.06x → 1.21x (rising), while the price went +6.5%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,506,464 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 1,501,984 | 1.00x | +6.8% |
| 2026-12-11 | 5 | 1,592,585 | 1.06x | +0.1% |
| 2026-12-15 (in progress) | 2 | 1,826,422 | 1.21x | -0.3% |
| **The 3 weeks** | 12 | 1,593,807 | **1.06x** | **+6.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹234.51 | ₹252.40 | ₹102.20 | 7.1% | ₹233.92 | ₹195.71 | 1,600,287 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹252.40 | 2026-11-02 | ₹252.40 |
| 1st bottom | 2026-11-09 | ₹221.51 |
| middle of the W | 2026-11-18 | ₹241.50 |
| 2nd bottom -4.0% | 2026-12-01 | ₹212.70 |
| Pivot | 2026-11-18 | ₹241.50 |
| Last close | 2026-12-15 | ₹234.51 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 147.0% from ₹102.20 (2026-03-30) to ₹252.40 (2026-11-02) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 5.0%; the stock's usual weekly range 8.4%); ranges 10.3%, 6.6%, 3.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 42.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 15.7% from the peak ₹252.40 (2026-11-02) to the low ₹212.70 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 15.7% against the Nifty 500's 1.4% over the same weeks: 11.1x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.4 months, 2026-11-02 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹212.70 (2026-12-01) is -4.0% against the first ₹221.51 (2026-11-09) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹241.50 (2026-11-18) is 4.3% below the peak ₹252.40 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹241.50 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 15.7% down from the top, 1.0 months from the start (2026-11-02) to the second bottom (2026-12-01) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 6.2 weeks, 2026-11-02 to 2026-12-15 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-11-13, 2026-12-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 99 (first third = 100); -2.4% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 18.2% over 4 weeks (2026-10-30 → 2026-11-27) and has improved for 3 weeks since; still 13.7% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +64.0%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -2.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-02 | Flat base forming for 31 sessions; pivot ₹252.40 is 7.6% above the last close ₹234.51 | no | flat depth, rs recovery |
| Cup with handle | 2026-08-03 | Breakout on 2026-09-04 over the pivot ₹190.25 on volume -44.2% vs normal; last close ₹234.51, +23.3% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, breakout volume, consolidation, rs recovery |
| Base on top of base | 2026-06-25 | Breakout on 2026-07-22 over the pivot ₹154.40 on volume +2491.4% vs normal; last close ₹234.51, +51.9% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows, consolidation, rs recovery, rs outperform |
| Flat base | 2026-05-11 | Breakout on 2026-06-25 over the pivot ₹149.83 on volume +297.4% vs normal; last close ₹234.51, +56.5% from the pivot | no | clear uptrend, rs recovery, rs outperform |
| Cup with handle | 2026-05-11 | Breakout on 2026-06-22 over the pivot ₹144.75 on volume +62.1% vs normal; last close ₹234.51, +62.0% from the pivot | no | clear uptrend, vs market, rounded, base length, shakeout, above 10wk, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-05-11 | Breakout on 2026-06-22 over the pivot ₹143.00 on volume +62.1% vs normal; last close ₹234.51, +64.0% from the pivot | no | clear uptrend, vs market, base length, second bottom, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
