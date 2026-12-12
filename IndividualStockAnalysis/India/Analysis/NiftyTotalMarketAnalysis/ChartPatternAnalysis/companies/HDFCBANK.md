# HDFCBANK — HDFC Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-11-04 over the pivot ₹734.90 on volume +58.8% vs normal; last close ₹870.90, +18.5% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, depth, base length, rs in base, rs recovery, rs outperform.

**§11:** +18.5% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/HDFCBANK.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -12.0%, Nifty 500 +2.0%, Nifty 100 +0.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-11-08 (31.1 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.08x the average day of the 10 weeks before them — about the same — week by week 1.50x → 0.90x → 0.69x (falling), while the price went +2.9%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (36,556,826 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 54,859,414 | 1.50x | +1.3% |
| 2026-12-04 | 5 | 32,726,382 | 0.90x | +0.6% |
| 2026-12-08 (in progress) | 2 | 25,242,996 | 0.69x | +1.0% |
| **The 3 weeks** | 11 | 39,414,142 | **1.08x** | **+2.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹870.90 | ₹1,008.00 | ₹669.20 | 13.6% | ₹784.60 | ₹763.43 | 37,310,475 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹749.30 | 2026-09-22 | ₹749.30 |
| 1st bottom | 2026-10-08 | ₹690.50 |
| middle of the W | 2026-10-16 | ₹734.90 |
| 2nd bottom -3.1% | 2026-10-28 | ₹669.20 |
| Pivot | 2026-10-16 | ₹734.90 |
| Breakout | 2026-11-04 | ₹736.70 |
| Last close | 2026-12-08 | ₹870.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 26.6% under the year's high ₹1,020.50 (2025-10-23) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 9.9% from ₹681.90 (2026-09-11) to ₹749.30 (2026-09-22) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 2.2%; the stock's usual weekly range 3.7%); ranges 3.8%, 13.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 86.9% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 10.7% from the peak ₹749.30 (2026-09-22) to the low ₹669.20 | ❌ **fail** |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 10.7% against the Nifty 500's 6.6% over the same weeks: 1.6x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.4 months, 2026-09-22 to 2026-11-04 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹669.20 (2026-10-28) is -3.1% against the first ₹690.50 (2026-10-08) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹734.90 (2026-10-16) is 1.9% below the peak ₹749.30 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹734.90 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +58.8% against the 50-day average on 2026-11-04 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹736.70, +0.2% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 10.7% down from the top, 1.2 months from the start (2026-09-22) to the second bottom (2026-10-28) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 5.8 weeks, 2026-09-22 to 2026-11-03 — a square box (4–7 weeks, 10.7% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 98 (first third = 100); -1.0% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 27.5% over 37 weeks (2025-12-12 → 2026-08-28) and has improved for 10 weeks since; still 23.7% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-11-03: the stock -6.9%, the Nifty 500 -1.4% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -1.0% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-04-16 | Breakout on 2026-07-06 over the pivot ₹820.05 on volume +72.1% vs normal; last close ₹870.90, +6.2% from the pivot | no | clear uptrend, prior uptrend, rs recovery, rs outperform |
| Base on top of base | 2026-06-18 | Breakout on 2026-07-06 over the pivot ₹807.00 on volume +72.1% vs normal; last close ₹870.90, +7.9% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-04-16 | Breakout on 2026-06-18 over the pivot ₹790.85 on volume +7.2% vs normal; last close ₹870.90, +10.1% from the pivot | no | clear uptrend, prior uptrend, depth, base length, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
