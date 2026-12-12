# VTL — Vardhman Textiles Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 67 sessions; pivot ₹596.60 is 12.7% above the last close ₹529.25.** Does not qualify — fails vs market, second bottom, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/VTL.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +22.5%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2003-01-14 (23.9 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.67x the average day of the 10 weeks before them — lighter — week by week 0.67x → 0.74x → 0.47x (mixed), while the price went +0.2%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (367,135 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 245,741 | 0.67x | -0.3% |
| 2026-12-04 | 5 | 272,715 | 0.74x | -0.4% |
| 2026-12-08 (in progress) | 2 | 172,057 | 0.47x | +0.8% |
| **The 3 weeks** | 11 | 244,605 | **0.67x** | **+0.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹529.25 | ₹688.00 | ₹391.00 | 23.1% | ₹520.65 | ₹576.78 | 313,623 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹637.85 | 2026-09-01 | ₹637.85 |
| 1st bottom | 2026-09-16 | ₹543.35 |
| middle of the W | 2026-09-24 | ₹596.60 |
| 2nd bottom -4.9% | 2026-10-01 | ₹516.55 |
| Pivot | 2026-09-24 | ₹596.60 |
| Last close | 2026-12-08 | ₹529.25 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 7.3% under the year's high ₹688.00 (2026-07-06); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 65.5% from ₹385.50 (2025-10-14) to ₹637.85 (2026-09-01) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 4.0%; the stock's usual weekly range 6.7%); ranges 12.2%, 6.5%, 3.5%, 4.7%, 5.5%, 2.5% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 10.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 19.0% from the peak ₹637.85 (2026-09-01) to the low ₹516.55 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 19.0% against the Nifty 500's 6.4% over the same weeks: 3.0x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.2 months, 2026-09-01 to 2026-12-08 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹516.55 (2026-10-01) is -4.9% against the first ₹543.35 (2026-09-16) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹596.60 (2026-09-24) is 6.5% below the peak ₹637.85 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹596.60 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 19.0% down from the top, 1.0 months from the start (2026-09-01) to the second bottom (2026-10-01) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 13.4 weeks, 2026-09-01 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-09-18), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 93 then 88 (first third = 100); -15.3% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 23.8% over 23 weeks (2026-07-03 → 2026-12-08) and has improved for 0 weeks since; still 23.8% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -14.5%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -1.9% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-09-24 | Flat base forming for 51 sessions; pivot ₹596.60 is 12.7% above the last close ₹529.25 | no | clear uptrend, flat depth, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-05-05 | Breakout on 2026-06-18 over the pivot ₹650.85 on volume +131.3% vs normal; last close ₹529.25, -18.7% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | market new lows |
| Double bottom | 2026-05-06 | Breakout on 2026-06-15 over the pivot ₹633.65 on volume +40.9% vs normal; last close ₹529.25, -16.5% from the pivot | no | vs market, base length, second bottom |
| Flat base | 2026-03-17 | Breakout on 2026-04-28 over the pivot ₹602.60 on volume +34.6% vs normal; last close ₹529.25, -12.2% from the pivot | no | flat depth, breakout volume |
| Base on top of base | 2026-02-26 | Breakout on 2026-03-17 over the pivot ₹552.00 on volume +204.6% vs normal; last close ₹529.25, -4.1% from the pivot | no | clear uptrend, second length, consolidation |
| Base on top of base | 2026-02-03 | Breakout on 2026-02-25 over the pivot ₹542.50 on volume -16.4% vs normal; last close ₹529.25, -2.4% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, second length, market new lows, breakout volume, consolidation |
| Double bottom | 2025-07-08 | Breakout on 2026-02-03 over the pivot ₹468.95 on volume +961.9% vs normal; last close ₹529.25, +12.9% from the pivot | no | vs market, base length, second bottom, rs recovery |
| Base on top of base | 2025-11-17 | Breakout on 2026-02-03 over the pivot ₹468.95 on volume +961.9% vs normal; last close ₹529.25, +12.9% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top, rs recovery |
| Double bottom | 2025-11-19 | Breakout on 2026-02-02 over the pivot ₹455.20 on volume +19.5% vs normal; last close ₹529.25, +16.3% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, breakout volume, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
