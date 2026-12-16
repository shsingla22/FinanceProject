# INNOVACAP — INNOVA CAPTAB LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 57 sessions; pivot ₹1,180.30 is 26.3% above the last close ₹934.25.** Does not qualify — fails vs market, base length, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/INNOVACAP.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 691). Its size segment is the Nifty Microcap 250. Over the last year: the stock +28.7%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2023-12-29 (3.0 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.40x the average day of the 10 weeks before them — lighter — week by week 0.42x → 0.28x → 0.69x (mixed), while the price went -5.3%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (144,318 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 60,085 | 0.42x | +1.5% |
| 2026-12-11 | 5 | 40,321 | 0.28x | -4.9% |
| 2026-12-15 (in progress) | 2 | 99,265 | 0.69x | -1.8% |
| **The 3 weeks** | 12 | 58,380 | **0.40x** | **-5.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹934.25 | ₹1,353.50 | ₹622.00 | 31.0% | ₹1,012.28 | ₹1,023.14 | 74,005 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,353.50 | 2026-09-23 | ₹1,353.50 |
| 1st bottom | 2026-10-22 | ₹952.00 |
| middle of the W | 2026-11-13 | ₹1,180.30 |
| 2nd bottom +0.1% | 2026-11-23 | ₹952.70 |
| Pivot | 2026-11-13 | ₹1,180.30 |
| Last close | 2026-12-15 | ₹934.25 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 117.6% from ₹622.00 (2026-03-02) to ₹1,353.50 (2026-09-23) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 4.7%; the stock's usual weekly range 7.8%); ranges 3.9%, 6.5%, 7.5%, 6.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 30.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-11-20) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 29.7% from the peak ₹1,353.50 (2026-09-23) to the low ₹952.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 29.7% against the Nifty 500's 5.8% over the same weeks: 5.2x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.7 months, 2026-09-23 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹952.70 (2026-11-23) is +0.1% against the first ₹952.00 (2026-10-22) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹1,180.30 (2026-11-13) is 12.8% below the peak ₹1,353.50 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹1,180.30 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 29.7% down from the top, 2.0 months from the start (2026-09-23) to the second bottom (2026-11-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 11.4 weeks, 2026-09-23 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-10-01); 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-16), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 90 then 79 (first third = 100); -31.9% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 31.9% over 12 weeks (2026-09-25 → 2026-12-15) and has improved for 0 weeks since; still 31.9% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -1.4%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -15.0% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-09-04 | Breakout on 2026-09-23 over the pivot ₹1,237.90 on volume +449.6% vs normal; last close ₹934.25, -24.5% from the pivot — since fallen below the base's last low | no | second length, consolidation |
| Base on top of base | 2026-08-11 | Breakout on 2026-09-04 over the pivot ₹1,155.80 on volume +335.0% vs normal; last close ₹934.25, -19.2% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | second length, market new lows, consolidation |
| Double bottom | 2026-07-15 | Breakout on 2026-08-11 over the pivot ₹983.15 on volume +207.5% vs normal; last close ₹934.25, -5.0% from the pivot | no | depth, vs market, base length, consolidation |
| Base on top of base | 2026-06-11 | Breakout on 2026-06-29 over the pivot ₹980.00 on volume -4.5% vs normal; last close ₹934.25, -4.7% from the pivot | no | clear uptrend, second length, market new lows, breakout volume, consolidation, rs in base |
| Base on top of base | 2026-05-05 | Breakout on 2026-06-11 over the pivot ₹942.00 on volume +343.8% vs normal; last close ₹934.25, -0.8% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows |
| Flat base | 2025-12-09 | Breakout on 2026-05-04 over the pivot ₹776.90 on volume +1489.9% vs normal; last close ₹934.25, +20.3% from the pivot | no | clear uptrend, prior uptrend, flat depth, heavy selling, three bottoms, rs recovery, rs outperform |
| Base on top of base | 2026-04-15 | Breakout on 2026-05-04 over the pivot ₹763.40 on volume +1489.9% vs normal; last close ₹934.25, +22.4% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery, rs outperform |
| Cup with handle | 2026-03-13 | Breakout on 2026-04-15 over the pivot ₹722.85 on volume +148.1% vs normal; last close ₹934.25, +29.2% from the pivot | no | clear uptrend, prior uptrend, depth, rounded, base length, shakeout, upper half, above 10wk, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-03-13 | Breakout on 2026-04-15 over the pivot ₹722.85 on volume +148.1% vs normal; last close ₹934.25, +29.2% from the pivot (2 other bases of the same kind, from 2025-12-09, 2026-01-23, broke out the same day) | no | clear uptrend, prior uptrend, depth, base length, second bottom, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
