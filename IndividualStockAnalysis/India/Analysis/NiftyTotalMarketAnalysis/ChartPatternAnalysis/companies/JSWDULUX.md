# JSWDULUX — JSW Dulux Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 252 sessions; pivot ₹337.62 is 26.9% above the last close ₹265.95.** Does not qualify — fails clear uptrend, prior uptrend, base length, three bottoms, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/JSWDULUX.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -23.6%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2001-06-28 (25.4 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.88x the average day of the 10 weeks before them — about the same — week by week 0.35x → 1.20x → 1.16x (mixed), while the price went -2.0%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (541,753 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 190,408 | 0.35x | +0.7% |
| 2026-12-04 | 5 | 649,264 | 1.20x | -2.1% |
| 2026-12-08 (in progress) | 2 | 630,855 | 1.16x | -0.6% |
| **The 3 weeks** | 11 | 479,060 | **0.88x** | **-2.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹265.95 | ₹374.50 | ₹257.15 | 29.0% | ₹280.70 | ₹300.54 | 520,575 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹374.50 | 2025-12-02 | ₹374.50 |
| 1st bottom | 2026-02-01 | ₹265.87 |
| middle of the W | 2026-07-01 | ₹337.62 |
| 2nd bottom -3.3% | 2026-11-04 | ₹257.15 |
| Pivot | 2026-07-01 | ₹337.62 |
| Last close | 2026-12-08 | ₹265.95 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 5.4% under the year's high ₹395.79 (2025-01-17); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 23.9% from ₹302.20 (2025-03-03) to ₹374.50 (2025-12-02) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 9.5%, 8.9%, 9.0%, 3.7%, 6.3%, 3.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 13.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 31.3% from the peak ₹374.50 (2025-12-02) to the low ₹257.15 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 31.3% against the Nifty 500's 14.8% over the same weeks: 2.1x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 12.2 months, 2025-12-02 to 2026-12-08 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹257.15 (2026-11-04) is -3.3% against the first ₹265.87 (2026-02-01) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹337.62 (2026-07-01) is 9.8% below the peak ₹374.50 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹337.62 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 31.3% down from the top, 11.1 months from the start (2025-12-02) to the second bottom (2026-11-04) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 50.4 weeks, 2025-12-02 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 2 down week(s) on 2x+ the 10-week average volume (2025-12-19, 2026-10-30); 2 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 3 bottom(s) in the lowest quarter of the base (weeks to 2026-02-01, 2026-07-24, 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ❌ **fail** |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 96 (first third = 100); -25.7% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 23.4% over 36 weeks (2026-04-02 → 2026-12-08) and has improved for 0 weeks since; still 23.4% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -16.1%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -9.3% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-23 | Right side of the W forming for 52 sessions; pivot ₹300.00 is 12.8% above the last close ₹265.95 | no | clear uptrend, prior uptrend, vs market, base length, second bottom, rs in base, rs recovery, rs outperform |
| Flat base | 2026-08-17 | Flat base forming for 78 sessions; pivot ₹326.80 is 22.9% above the last close ₹265.95 | no | clear uptrend, prior uptrend, flat depth, sideways, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-03-27 | Breakout on 2026-05-29 over the pivot ₹307.00 on volume +958.2% vs normal; last close ₹265.95, -13.4% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, market new lows, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-02-25 | Breakout on 2026-03-27 over the pivot ₹294.10 on volume +18.8% vs normal; last close ₹265.95, -9.6% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, rounded, base length, upper half, above 10wk, no wedge, breakout volume, rs recovery, rs outperform |
| Double bottom | 2026-02-25 | Breakout on 2026-03-27 over the pivot ₹294.10 on volume +18.8% vs normal; last close ₹265.95, -9.6% from the pivot | no | clear uptrend, prior uptrend, base length, second bottom, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
