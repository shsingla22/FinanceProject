# AEQUS — Aequs Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 8 sessions; pivot ₹246.00 is 10.4% above the last close ₹222.79.** Does not qualify — fails clear uptrend, vs market, rounded, base length, upper half, above 10wk, rs in base, rs recovery.

![weekly chart with the general market](../charts/AEQUS.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +47.3%, Nifty 500 +3.4%, Nifty Smallcap 250 +11.6%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2025-12-10 (1.0 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.61x the average day of the 10 weeks before them — lighter — week by week 0.98x → 0.32x → 0.43x (mixed), while the price went +0.1%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (5,552,369 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 5,421,502 | 0.98x | +8.8% |
| 2026-12-11 | 5 | 1,796,211 | 0.32x | -7.0% |
| 2026-12-15 (in progress) | 2 | 2,409,395 | 0.43x | -1.1% |
| **The 3 weeks** | 12 | 3,408,946 | **0.61x** | **+0.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹222.79 | ₹294.70 | ₹113.30 | 24.4% | ₹231.74 | ₹233.31 | 4,357,656 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹248.80 | 2026-11-13 | ₹248.80 |
| cup low −14% ₹214.74 | 2026-11-25 | ₹214.74 |
| Pivot | 2026-12-04 | ₹246.00 |
| Last close | 2026-12-15 | ₹222.79 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 15.6% under the year's high ₹294.70 (2026-10-06) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 119.6% from ₹113.30 (2026-03-16) to ₹248.80 (2026-11-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 6.0%; the stock's usual weekly range 10.1%); ranges 12.2%, 8.9%, 5.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 70.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 13.7% from the left peak ₹248.80 (2026-11-13) to the low ₹214.74 (2026-11-25) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 13.7% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 13.7% against the Nifty 500's 1.4% over the same weeks: 9.7x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 4 weekly closes (50.0%) in its lower third (≤ ₹226.09) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.1 months, 2026-11-13 to 2026-12-15 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 8 sessions (1.6 weeks) from 2026-12-04 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹216.62 on 2026-12-14, 5.8% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 21.7% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹216.62 against the base's midpoint ₹231.77 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹216.62 against the 10-week average ₹231.34 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 11.9% from the pivot ₹246.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹246.00 is 1.1% below the left peak ₹248.80 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 13.7% down from the top, 0.4 months from the start (2026-11-13) to the low (2026-11-25) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.4 weeks, 2026-11-13 to 2026-12-15 — a square box (4–7 weeks, 13.7% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-13), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 95 (first third = 100); -10.3% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 26.8% over 11 weeks (2026-10-01 → 2026-12-15) and has improved for 0 weeks since; still 26.8% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +9.5%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -4.3% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-13 | Right side of the W forming for 22 sessions; pivot ₹246.00 is 10.4% above the last close ₹222.79 | no | clear uptrend, vs market, base length, rs in base, rs recovery |
| Flat base | 2026-11-13 | Flat base forming for 22 sessions; pivot ₹248.80 is 11.7% above the last close ₹222.79 | no | clear uptrend, flat length, rs in base, rs recovery |
| Double bottom | 2026-07-09 | Breakout on 2026-09-29 over the pivot ₹271.21 on volume +230.1% vs normal; last close ₹222.79, -17.9% from the pivot | no | vs market, base length |
| High tight flag | 2026-04-27 | Breakout on 2026-06-22 over the pivot ₹225.45 on volume +307.9% vs normal; last close ₹222.79, -1.2% from the pivot (the same base also meets the high tight flag rules) | no | pole gain, flag volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
