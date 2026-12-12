# SAKAR — SAKAR HEALTHCARE LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 18 sessions; pivot ₹1,085.00 is 0.7% above the last close ₹1,077.15.** Does not qualify — fails vs market, rounded, base length, upper half, above 10wk, handle drop, rs in base, rs recovery.

![weekly chart with the general market](../charts/SAKAR.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,088). It ranks 1,088 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +175.5%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2019-04-11 (7.7 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.43x the average day of the 10 weeks before them — lighter — week by week 0.38x → 0.42x → 0.57x (rising), while the price went +5.3%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (131,243 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 49,921 | 0.38x | -5.5% |
| 2026-12-04 | 5 | 54,900 | 0.42x | +6.4% |
| 2026-12-08 (in progress) | 2 | 74,746 | 0.57x | +4.7% |
| **The 3 weeks** | 11 | 56,698 | **0.43x** | **+5.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,077.15 | ₹1,229.85 | ₹352.50 | 12.4% | ₹995.09 | ₹936.95 | 114,317 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,229.85 | 2026-09-23 | ₹1,229.85 |
| cup low −30% ₹855.70 | 2026-10-23 | ₹855.70 |
| Pivot | 2026-11-12 | ₹1,085.00 |
| Last close | 2026-12-08 | ₹1,077.15 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 272.7% from ₹330.00 (2025-09-16) to ₹1,229.85 (2026-09-23) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 7.4%; the stock's usual weekly range 12.4%); ranges 8.3%, 9.3%, 8.6%, 8.3%, 4.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 71.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 30.4% from the left peak ₹1,229.85 (2026-09-23) to the low ₹855.70 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 30.4% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 30.4% against the Nifty 500's 6.6% over the same weeks: 4.6x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 3 of the cup's 8 weekly closes (37.5%) in its lower third (≤ ₹980.42) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.5 months, 2026-09-23 to 2026-12-08 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-12 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹946.50 on 2026-11-25, 5.4% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 28.7% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹946.50 against the base's midpoint ₹1,042.78 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹946.50 against the 10-week average ₹1,004.72 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 12.8% from the pivot ₹1,085.00 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,085.00 is 11.8% below the left peak ₹1,229.85 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 30.4% down from the top, 1.0 months from the start (2026-09-23) to the low (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 10.4 weeks, 2026-09-23 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-09), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 91 then 90 (first third = 100); -11.7% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 21.8% over 10 weeks (2026-09-18 → 2026-11-27) and has improved for 2 weeks since; still 14.1% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +40.3%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +2.8% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-12 | Flat base forming for 18 sessions; pivot ₹1,085.00 is 0.7% above the last close ₹1,077.15 | no | clear uptrend, flat length, consolidation, rs recovery |
| Base on top of base | 2026-07-14 | Breakout on 2026-09-07 over the pivot ₹1,024.00 on volume +99.4% vs normal; last close ₹1,077.15, +5.2% from the pivot (the same base also meets the flat base rules) | no | on top, market new lows |
| Cup with handle | 2026-06-16 | Breakout on 2026-07-14 over the pivot ₹879.20 on volume +265.6% vs normal; last close ₹1,077.15, +22.5% from the pivot | no | depth, vs market, rounded, base length, upper half, consolidation |
| Double bottom | 2026-06-16 | Breakout on 2026-07-14 over the pivot ₹879.20 on volume +265.6% vs normal; last close ₹1,077.15, +22.5% from the pivot | no | depth, vs market, base length, second bottom, consolidation |
| Flat base | 2026-06-01 | Breakout on 2026-07-14 over the pivot ₹889.95 on volume +265.6% vs normal; last close ₹1,077.15, +21.0% from the pivot | no | flat depth |
| Base on top of base | 2026-04-13 | Breakout on 2026-05-15 over the pivot ₹661.95 on volume +845.7% vs normal; last close ₹1,077.15, +62.7% from the pivot | no | on top, market new lows, consolidation |
| Base on top of base | 2026-02-20 | Breakout on 2026-04-10 over the pivot ₹583.95 on volume +17.5% vs normal; last close ₹1,077.15, +84.5% from the pivot (the same base also meets the flat base rules) | no | short advance, breakout volume |
| Double bottom | 2025-12-12 | Breakout on 2026-02-09 over the pivot ₹439.00 on volume +870.9% vs normal; last close ₹1,077.15, +145.4% from the pivot | no | vs market, base length |
| Base on top of base | 2025-12-11 | Breakout on 2026-02-09 over the pivot ₹465.00 on volume +870.9% vs normal; last close ₹1,077.15, +131.6% from the pivot (the same base also meets the flat base rules) | no | three bottoms |
| Double bottom | 2025-11-12 | Breakout on 2025-12-11 over the pivot ₹397.45 on volume +470.6% vs normal; last close ₹1,077.15, +171.0% from the pivot | no | vs market, base length |
| Base on top of base | 2025-06-18 | Breakout on 2025-12-11 over the pivot ₹411.80 on volume +470.6% vs normal; last close ₹1,077.15, +161.6% from the pivot (the same base also meets the base on top of base and flat base rules) | no | clear uptrend, market new lows |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
