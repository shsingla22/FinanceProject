# BAJAJHCARE — Bajaj Healthcare Limited

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-12-14 over the pivot ₹371.80 on volume +4966.1% vs normal; last close ₹414.05, +11.4% from the pivot.** Does not qualify — fails clear uptrend, upper half.

**§11:** +11.4% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/BAJAJHCARE.png)

**The market around it.** Not in the Nifty Total Market. Its size segment is the Nifty 500. Over the last year: the stock -0.4%, Nifty 500 +2.9%. The Nifty 500 is in uptrend today.

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 8.97x the average day of the 10 weeks before them — heavier — week by week 1.00x → 0.51x → 50.04x (mixed), while the price went +18.2%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (157,575 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 156,871 | 1.00x | +2.0% |
| 2026-12-11 | 5 | 80,890 | 0.51x | -4.5% |
| 2026-12-15 (in progress) | 2 | 7,885,096 | 50.04x | +21.3% |
| **The 3 weeks** | 12 | 1,413,250 | **8.97x** | **+18.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹414.05 | ₹434.85 | ₹272.35 | 4.8% | ₹338.20 | ₹330.06 | 455,267 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹394.00 | 2026-07-20 | ₹394.00 |
| 1st bottom | 2026-09-16 | ₹313.05 |
| middle of the W | 2026-09-24 | ₹364.40 |
| 2nd bottom -0.6% | 2026-10-09 | ₹311.10 |
| Pivot | 2026-12-01 | ₹371.80 |
| Breakout | 2026-12-14 | ₹382.45 |
| Last close | 2026-12-15 | ₹414.05 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 28.7% under the year's high ₹552.60 (2025-07-15) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 44.7% from ₹272.35 (2026-05-18) to ₹394.00 (2026-07-20) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.9%; the stock's usual weekly range 8.2%); ranges 6.6%, 6.1%, 3.5%, 11.1%, 7.8%, 6.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-28) traded 28.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-16, 2026-11-27); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 21.0% from the peak ₹394.00 (2026-07-20) to the low ₹311.10 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 21.0% against the Nifty 500's 9.2% over the same weeks: 2.3x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 4.8 months, 2026-07-20 to 2026-12-14 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹311.10 (2026-10-09) is -0.6% against the first ₹313.05 (2026-09-16) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹364.40 (2026-09-24) is 7.5% below the peak ₹394.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹371.80 (2026-12-01) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 9 sessions (1.8 weeks) from 2026-12-01 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹340.00 on 2026-12-11, 1.7% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 42.4% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹340.00 against the base's midpoint ₹352.55 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹340.00 against the 10-week average ₹328.80 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 8.6% from the pivot ₹371.80 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +4966.1% against the 50-day average on 2026-12-14 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹382.45, +2.9% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 21.0% down from the top, 2.7 months from the start (2026-07-20) to the second bottom (2026-10-09) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 20.2 weeks, 2026-07-20 to 2026-12-11 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-07-24), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 106 then 100 (first third = 100); -0.2% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 28.7% over 21 weeks (2025-12-19 → 2026-05-15) and has improved for 30 weeks since; still 20.3% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock +20.8%, the Nifty 500 +9.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +0.7% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-09-23 | Breakout on 2026-12-14 over the pivot ₹371.80 on volume +4966.1% vs normal; last close ₹414.05, +11.4% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top |
| Double bottom | 2026-09-24 | Breakout on 2026-12-01 over the pivot ₹351.00 on volume +207.0% vs normal; last close ₹414.05, +18.0% from the pivot | no | clear uptrend, vs market, base length |
| Flat base | 2026-08-31 | Breakout on 2026-09-23 over the pivot ₹344.90 on volume +94.6% vs normal; last close ₹414.05, +20.0% from the pivot | no | clear uptrend, prior uptrend, flat length, consolidation, rs recovery |
| Double bottom | 2025-12-24 | Breakout on 2026-07-16 over the pivot ₹361.90 on volume +26.9% vs normal; last close ₹414.05, +14.4% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, middle, breakout volume, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-06-29 | Breakout on 2026-07-16 over the pivot ₹369.00 on volume +26.9% vs normal; last close ₹414.05, +12.2% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, breakout volume, consolidation, rs recovery, rs outperform |
| Flat base | 2026-05-27 | Breakout on 2026-06-18 over the pivot ₹314.90 on volume +473.3% vs normal; last close ₹414.05, +31.5% from the pivot | no | clear uptrend, prior uptrend, flat length, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
