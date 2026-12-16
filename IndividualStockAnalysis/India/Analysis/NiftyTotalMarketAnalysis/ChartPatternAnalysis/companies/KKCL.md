# KKCL — KEWAL KIRAN CLOTHING LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 23 sessions; pivot ₹427.50 is 8.3% above the last close ₹394.85.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/KKCL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,031). It ranks 1,031 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -20.4%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2006-04-13 (20.7 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.79x the average day of the 10 weeks before them — about the same — week by week 0.43x → 1.06x → 0.99x (mixed), while the price went -4.2%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (43,790 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 18,964 | 0.43x | -0.6% |
| 2026-12-11 | 5 | 46,510 | 1.06x | -1.1% |
| 2026-12-15 (in progress) | 2 | 43,504 | 0.99x | -2.5% |
| **The 3 weeks** | 12 | 34,532 | **0.79x** | **-4.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹394.85 | ₹568.05 | ₹391.50 | 30.5% | ₹418.77 | ₹464.92 | 44,615 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹447.00 | 2026-11-12 | ₹447.00 |
| 1st bottom | 2026-11-23 | ₹402.20 |
| middle of the W | 2026-11-30 | ₹427.50 |
| 2nd bottom -2.7% | 2026-12-10 | ₹391.50 |
| Pivot | 2026-11-30 | ₹427.50 |
| Last close | 2026-12-15 | ₹394.85 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 21.3% under the year's high ₹568.05 (2026-08-05) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 11.8% from ₹399.90 (2026-10-23) to ₹447.00 (2026-11-12) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 3.9%; the stock's usual weekly range 6.5%); ranges 5.7%, 6.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 24.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 12.4% from the peak ₹447.00 (2026-11-12) to the low ₹391.50 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 12.4% against the Nifty 500's 1.4% over the same weeks: 8.8x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.1 months, 2026-11-12 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹391.50 (2026-12-10) is -2.7% against the first ₹402.20 (2026-11-23) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹427.50 (2026-11-30) is 4.4% below the peak ₹447.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹427.50 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 12.4% down from the top, 0.9 months from the start (2026-11-12) to the second bottom (2026-12-10) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.6 weeks, 2026-11-12 to 2026-12-15 — a square box (4–7 weeks, 12.4% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-11-20); 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 93 (first third = 100); -11.0% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 27.6% over 44 weeks (2026-02-13 → 2026-12-15) and has improved for 0 weeks since; still 27.6% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -14.4%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -9.3% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-03 | Breakout on 2026-08-04 over the pivot ₹516.95 on volume +735.9% vs normal; last close ₹394.85, -23.6% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows, rs in base, rs recovery |
| Cup with handle | 2026-05-08 | Breakout on 2026-07-03 over the pivot ₹512.00 on volume +2262.8% vs normal; last close ₹394.85, -22.9% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, base length, shakeout, no wedge, rs recovery |
| Base on top of base | 2026-05-06 | Breakout on 2026-07-03 over the pivot ₹512.00 on volume +2262.8% vs normal; last close ₹394.85, -22.9% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, on top, market new lows, rs recovery |
| Cup with handle | 2026-02-11 | Breakout on 2026-05-06 over the pivot ₹495.00 on volume +156.9% vs normal; last close ₹394.85, -20.2% from the pivot — since fallen below the base's last low | no | clear uptrend, rounded, upper half, above 10wk, rs recovery, rs outperform |
| Double bottom | 2025-11-19 | Breakout on 2026-02-10 over the pivot ₹505.00 on volume +113.4% vs normal; last close ₹394.85, -21.8% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, handle length, upper half, above 10wk, handle drop, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
