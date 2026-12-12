# ICICIPRULI — ICICI Prudential Life Insurance Company Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 101 sessions; pivot ₹499.00 is 6.9% above the last close ₹467.00.** Does not qualify — fails clear uptrend, prior uptrend, upper half, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/ICICIPRULI.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -24.3%, Nifty 500 +2.0%, Nifty Midcap 150 +2.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2016-09-29 (10.2 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.65x the average day of the 10 weeks before them — lighter — week by week 0.73x → 0.72x → 0.30x (falling), while the price went +1.1%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,854,470 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 1,358,739 | 0.73x | +1.3% |
| 2026-12-04 | 5 | 1,328,158 | 0.72x | +1.1% |
| 2026-12-08 (in progress) | 2 | 548,222 | 0.30x | -1.3% |
| **The 3 weeks** | 11 | 1,197,472 | **0.65x** | **+1.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹467.00 | ₹706.80 | ₹401.65 | 33.9% | ₹450.09 | ₹479.22 | 1,655,803 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹531.95 | 2026-07-15 | ₹531.95 |
| 1st bottom | 2026-09-10 | ₹455.30 |
| middle of the W | 2026-09-18 | ₹501.45 |
| 2nd bottom -3.0% | 2026-10-01 | ₹441.80 |
| Pivot | 2026-12-01 | ₹499.00 |
| Last close | 2026-12-08 | ₹467.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 24.7% under the year's high ₹706.80 (2026-01-13) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 15.8% from ₹459.50 (2026-06-11) to ₹531.95 (2026-07-15) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.0%; the stock's usual weekly range 5.0%); ranges 8.3%, 9.5%, 5.8%, 6.3%, 6.3%, 3.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-09) traded 55.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-10-16) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 16.9% from the peak ₹531.95 (2026-07-15) to the low ₹441.80 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 16.9% against the Nifty 500's 8.2% over the same weeks: 2.1x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 4.8 months, 2026-07-15 to 2026-12-08 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹441.80 (2026-10-01) is -3.0% against the first ₹455.30 (2026-09-10) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹501.45 (2026-09-18) is 5.7% below the peak ₹531.95 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹499.00 (2026-12-01) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 6 sessions (1.2 weeks) from 2026-12-01 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹464.05 on 2026-12-08, 1.8% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 32.5% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹464.05 against the base's midpoint ₹486.88 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹464.05 against the 10-week average ₹450.09 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 7.0% from the pivot ₹499.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 16.9% down from the top, 2.6 months from the start (2026-07-15) to the second bottom (2026-10-01) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 20.2 weeks, 2026-07-15 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-09-11, 2026-10-01), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | a head-and-shoulders bottom: shoulders 2026-10-01 ₹441.80 and 2026-11-18 ₹440.65, head 2026-10-27 ₹401.65 | ❌ **fail** |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 89 (first third = 100); -9.7% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 36.2% over 43 weeks (2026-01-09 → 2026-11-08) and has improved for 5 weeks since; still 34.2% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -1.8%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +2.7% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-02-04 | Breakout on 2026-02-25 over the pivot ₹667.80 on volume -53.2% vs normal; last close ₹467.00, -30.1% from the pivot — since fallen below the base's last low | no | prior uptrend, flat length, breakout volume, consolidation |
| Base on top of base | 2025-12-10 | Breakout on 2025-12-31 over the pivot ₹658.00 on volume +25.1% vs normal; last close ₹467.00, -29.0% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, second length, market new lows, breakout volume, consolidation, rs recovery |
| Cup with handle | 2025-08-18 | Breakout on 2025-12-10 over the pivot ₹635.30 on volume +46.3% vs normal; last close ₹467.00, -26.5% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, depth, vs market, upper half, above 10wk, rs recovery, rs outperform |
| Double bottom | 2025-07-15 | Breakout on 2025-12-10 over the pivot ₹635.30 on volume +46.3% vs normal; last close ₹467.00, -26.5% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, upper half, above 10wk, rs recovery, rs outperform |
| Base on top of base | 2025-11-12 | Breakout on 2025-12-10 over the pivot ₹635.30 on volume +46.3% vs normal; last close ₹467.00, -26.5% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, market new lows, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
