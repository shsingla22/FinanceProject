# JSWCEMENT — JSW Cement Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 10 sessions; pivot ₹141.08 is 14.8% above the last close ₹122.86.** Does not qualify — fails clear uptrend, vs market, upper half, handle drop, rs recovery, rs outperform.

![weekly chart with the general market](../charts/JSWCEMENT.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +9.4%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2025-08-14 (1.3 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 2.68x the average day of the 10 weeks before them — heavier — week by week 5.91x → 0.42x → 0.28x (falling), while the price went -0.8%: **heavier volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (2,816,621 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 16,651,835 | 5.91x | +1.8% |
| 2026-12-11 | 5 | 1,171,095 | 0.42x | -1.2% |
| 2026-12-15 (in progress) | 2 | 781,655 | 0.28x | -1.4% |
| **The 3 weeks** | 12 | 7,556,497 | **2.68x** | **-0.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹122.86 | ₹143.40 | ₹109.20 | 14.3% | ₹122.02 | ₹125.41 | 4,008,037 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹143.40 | 2026-07-21 | ₹143.40 |
| cup low −24% ₹109.62 | 2026-10-01 | ₹109.62 |
| Pivot | 2026-12-02 | ₹141.08 |
| Last close | 2026-12-15 | ₹122.86 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 11.6% under the year's high ₹162.15 (2025-09-04) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 34.5% from ₹106.65 (2025-12-04) to ₹143.40 (2026-07-21) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 3.5%; the stock's usual weekly range 5.9%); ranges 4.5%, 3.2%, 4.1%, 13.8%, 4.8%, 3.0% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-18) traded 36.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-09, 2026-10-23, 2026-11-08, 2026-12-04); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 23.6% from the left peak ₹143.40 (2026-07-21) to the low ₹109.62 (2026-10-01) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 23.6% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 23.6% against the Nifty 500's 8.2% over the same weeks: 2.9x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 8 of the cup's 16 weekly closes (50.0%) in its lower third (≤ ₹120.88) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 4.8 months, 2026-07-21 to 2026-12-15 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 10 sessions (2.0 weeks) from 2026-12-02 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹122.20 on 2026-12-15, 2.9% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 25.9% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹122.20 against the base's midpoint ₹126.51 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹122.20 against the 10-week average ₹122.02 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 13.4% from the pivot ₹141.08 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹141.08 is 1.6% below the left peak ₹143.40 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 23.6% down from the top, 2.4 months from the start (2026-07-21) to the low (2026-10-01) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 20.4 weeks, 2026-07-21 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 2 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-09-18), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 95 (first third = 100); -12.0% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 16.7% over 30 weeks (2026-05-22 → 2026-12-15) and has improved for 0 weeks since; still 16.7% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -5.9%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -3.8% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-30 | Second base forming for 12 sessions; pivot ₹141.08 is 14.8% above the last close ₹122.86 | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs in base, rs recovery, rs outperform |
| Flat base | 2026-11-06 | Breakout on 2026-11-30 over the pivot ₹127.90 on volume +121.5% vs normal; last close ₹122.86, -3.9% from the pivot | no | clear uptrend, prior uptrend, flat length, consolidation, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-02-05 | Breakout on 2026-05-22 over the pivot ₹137.83 on volume +4564.9% vs normal; last close ₹122.86, -10.9% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top |
| Double bottom | 2026-01-07 | Breakout on 2026-02-05 over the pivot ₹123.20 on volume +1690.0% vs normal; last close ₹122.86, -0.3% from the pivot | no | clear uptrend, prior uptrend, depth, base length, second bottom, rs in base, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
