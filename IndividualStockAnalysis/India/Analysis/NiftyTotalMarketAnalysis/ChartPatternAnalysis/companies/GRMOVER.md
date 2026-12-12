# GRMOVER — GRM OVERSEAS LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-10-14 over the pivot ₹92.29 on volume +205.3% vs normal; last close ₹74.08, -19.7% from the pivot — since fallen below the base's last low.** Does not qualify — fails clear uptrend, prior uptrend, vs market, handle length, upper half, above 10wk, handle drop, rs in base, rs recovery, rs outperform.

**§11:** -19.7% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/GRMOVER.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,247). It ranks 1,247 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -53.3%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2022-09-07 (4.3 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.78x the average day of the 10 weeks before them — about the same — week by week 0.79x → 0.83x → 0.64x (mixed), while the price went -10.1%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,975,401 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 1,552,713 | 0.79x | -6.8% |
| 2026-12-04 | 5 | 1,644,975 | 0.83x | -3.7% |
| 2026-12-08 (in progress) | 2 | 1,264,720 | 0.64x | +0.3% |
| **The 3 weeks** | 11 | 1,542,288 | **0.78x** | **-10.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹74.08 | ₹185.45 | ₹69.69 | 60.1% | ₹84.20 | ₹94.30 | 1,963,787 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹102.21 | 2026-07-06 | ₹102.21 |
| 1st bottom | 2026-07-30 | ₹85.55 |
| middle of the W | 2026-08-03 | ₹96.49 |
| 2nd bottom +0.5% | 2026-08-20 | ₹86.00 |
| Pivot | 2026-08-24 | ₹92.29 |
| Breakout | 2026-10-14 | ₹93.58 |
| Last close | 2026-12-08 | ₹74.08 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 44.9% under the year's high ₹185.45 (2025-12-24) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 24.7% from ₹81.95 (2026-06-11) to ₹102.21 (2026-07-06) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.2%; the stock's usual weekly range 7.0%); ranges 8.0%, 8.1%, 6.3%, 7.3%, 7.0%, 18.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-24) traded 33.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-16); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 16.3% from the peak ₹102.21 (2026-07-06) to the low ₹85.55 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 16.3% against the Nifty 500's 2.2% over the same weeks: 7.3x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.3 months, 2026-07-06 to 2026-10-14 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹86.00 (2026-08-20) is +0.5% against the first ₹85.55 (2026-07-30) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹96.49 (2026-08-03) is 5.6% below the peak ₹102.21 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹92.29 (2026-08-24) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 35 sessions (7.0 weeks) from 2026-08-24 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹77.00 on 2026-10-01, 11.6% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 82.5% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹77.00 against the base's midpoint ₹93.88 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹77.00 against the 10-week average ₹85.49 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 16.6% from the pivot ₹92.29 | ❌ **fail** |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +205.3% against the 50-day average on 2026-10-14 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹93.58, +1.4% over the pivot, in the lower half of the day's range | ❌ **fail** |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 16.3% down from the top, 1.5 months from the start (2026-07-06) to the second bottom (2026-08-20) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 14.0 weeks, 2026-07-06 to 2026-10-13 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-07-24), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 94 (first third = 100); -1.4% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 53.0% over 20 weeks (2026-05-15 → 2026-10-01) and has improved for 2 weeks since; still 45.6% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-10-13: the stock -46.0%, the Nifty 500 -1.1% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +9.4% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2025-11-19 | Breakout on 2025-12-23 over the pivot ₹167.67 on volume +170.1% vs normal; last close ₹74.08, -55.8% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | short advance, market new lows |
| Double bottom | 2025-11-20 | Breakout on 2025-12-22 over the pivot ₹160.00 on volume -8.8% vs normal; last close ₹74.08, -53.7% from the pivot | no | vs market, base length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
