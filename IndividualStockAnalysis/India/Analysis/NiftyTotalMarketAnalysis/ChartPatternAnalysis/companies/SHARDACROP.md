# SHARDACROP — Sharda Cropchem Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 5 sessions; pivot ₹707.75 is 5.9% above the last close ₹668.10.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/SHARDACROP.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -23.1%, Nifty 500 +1.6%, Nifty Microcap 250 +11.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2014-09-23 (12.2 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.73x the average day of the 10 weeks before them — lighter — week by week 1.01x → 0.54x → 0.70x (mixed), while the price went +1.1%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (135,122 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 135,944 | 1.01x | +3.4% |
| 2026-12-04 | 5 | 73,353 | 0.54x | -0.6% |
| 2026-12-11 | 5 | 95,235 | 0.70x | -1.7% |
| **The 3 weeks** | 14 | 99,051 | **0.73x** | **+1.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹668.10 | ₹1,297.00 | ₹622.50 | 48.5% | ₹686.71 | ₹785.22 | 128,613 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹750.00 | 2026-11-12 | ₹750.00 |
| cup low −15% ₹638.00 | 2026-11-23 | ₹638.00 |
| Pivot | 2026-12-07 | ₹707.75 |
| Last close | 2026-12-11 | ₹668.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 42.2% under the year's high ₹1,297.00 (2026-02-13) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 20.5% from ₹622.50 (2026-10-26) to ₹750.00 (2026-11-12) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 1 (range ≤ 4.8%; the stock's usual weekly range 8.0%); ranges 7.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-11) traded 82.3% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 14.9% from the left peak ₹750.00 (2026-11-12) to the low ₹638.00 (2026-11-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 14.9% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.9% against the Nifty 500's 1.4% over the same weeks: 10.6x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 5 weekly closes (40.0%) in its lower third (≤ ₹675.33) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.0 months, 2026-11-12 to 2026-12-11 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-12-07 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹658.00 on 2026-12-11, 1.5% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 74.6% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹658.00 against the base's midpoint ₹694.00 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹658.00 against the 10-week average ₹686.71 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 7.0% from the pivot ₹707.75 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹707.75 is 5.6% below the left peak ₹750.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.9% down from the top, 0.4 months from the start (2026-11-12) to the low (2026-11-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.2 weeks, 2026-11-12 to 2026-12-11 — a square box (4–7 weeks, 14.9% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 95 (first third = 100); -10.4% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 49.1% over 40 weeks (2026-02-13 → 2026-11-20) and has improved for 3 weeks since; still 48.8% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock -23.7%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -9.2% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-12 | Flat base forming for 21 sessions; pivot ₹750.00 is 12.3% above the last close ₹668.10 | no | clear uptrend, prior uptrend, flat length, rs in base, rs recovery, rs outperform |
| Cup with handle | 2025-10-30 | Breakout on 2026-01-29 over the pivot ₹949.70 on volume +1794.2% vs normal; last close ₹668.10, -29.7% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, upper half, above 10wk, handle drop, rs recovery, rs outperform |
| Double bottom | 2025-10-30 | Breakout on 2026-01-29 over the pivot ₹949.70 on volume +1794.2% vs normal; last close ₹668.10, -29.7% from the pivot (2 other bases of the same kind, from 2025-12-16, 2025-09-02, broke out the same day) | no | clear uptrend, vs market, second bottom, rs recovery, rs outperform |
| Flat base | 2025-12-16 | Breakout on 2026-01-29 over the pivot ₹949.70 on volume +1794.2% vs normal; last close ₹668.10, -29.7% from the pivot — since fallen below the base's last low | no | clear uptrend, flat depth, sideways, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
