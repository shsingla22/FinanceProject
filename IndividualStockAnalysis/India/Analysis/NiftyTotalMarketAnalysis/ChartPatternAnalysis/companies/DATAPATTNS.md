# DATAPATTNS — Data Patterns (India) Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-08-18 over the pivot ₹4,625.00 on volume +22.8% vs normal; last close ₹4,812.00, +4.0% from the pivot.** Does not qualify — fails vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume, consolidation.

**§11:** +4.0% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/DATAPATTNS.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +66.2%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2021-12-24 (5.0 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.93x the average day of the 10 weeks before them — heavier — week by week 1.20x → 1.18x → 5.23x (mixed), while the price went +14.2%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (578,064 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 695,792 | 1.20x | +2.9% |
| 2026-12-04 | 5 | 684,472 | 1.18x | +1.7% |
| 2026-12-08 (in progress) | 2 | 3,020,760 | 5.23x | +9.1% |
| **The 3 weeks** | 11 | 1,113,368 | **1.93x** | **+14.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹4,812.00 | ₹5,000.00 | ₹2,131.00 | 3.8% | ₹4,149.48 | ₹4,342.82 | 679,552 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹4,831.70 | 2026-07-23 | ₹4,831.70 |
| cup low −15% ₹4,090.00 | 2026-07-31 | ₹4,090.00 |
| Pivot | 2026-08-04 | ₹4,625.00 |
| Breakout | 2026-08-18 | ₹4,737.20 |
| Last close | 2026-12-08 | ₹4,812.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 2.5% under the year's high ₹4,955.90 (2026-06-19); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 126.7% from ₹2,131.00 (2026-01-27) to ₹4,831.70 (2026-07-23) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 5.9%; the stock's usual weekly range 9.9%); ranges 8.9%, 5.9%, 11.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-07) traded 62.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 15.4% from the left peak ₹4,831.70 (2026-07-23) to the low ₹4,090.00 (2026-07-31) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 15.4% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 15.4% against the Nifty 500's 0.3% over the same weeks: 51.1x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 1 of the cup's 3 weekly closes (33.3%) in its lower third (≤ ₹4,337.23) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.9 months, 2026-07-23 to 2026-08-18 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 10 sessions (2.0 weeks) from 2026-08-04 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹4,271.80 on 2026-08-06, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 43.3% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹4,271.80 against the base's midpoint ₹4,460.85 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹4,271.80 against the 10-week average ₹4,428.09 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 7.6% from the pivot ₹4,625.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹4,625.00 is 4.3% below the left peak ₹4,831.70 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +22.8% against the 50-day average on 2026-08-18 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹4,737.20, +2.4% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 15.4% down from the top, 0.3 months from the start (2026-07-23) to the low (2026-07-31) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.6 weeks, 2026-07-23 to 2026-08-17 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-07-24), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 100 (first third = 100); -3.9% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 16.0% over 4 weeks (2026-06-19 → 2026-07-17) and has improved for 5 weeks since; still 7.8% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-08-17: the stock +59.4%, the Nifty 500 -0.8% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +3.3% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-06-19 | Breakout on 2026-08-18 over the pivot ₹4,625.00 on volume +22.8% vs normal; last close ₹4,812.00, +4.0% from the pivot | no | vs market, base length, shakeout, upper half, above 10wk, no wedge, breakout volume |
| Base on top of base | 2026-04-23 | Breakout on 2026-06-09 over the pivot ₹4,320.00 on volume +232.3% vs normal; last close ₹4,812.00, +11.4% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, short advance, market new lows |
| Base on top of base | 2026-03-06 | Breakout on 2026-04-22 over the pivot ₹3,699.00 on volume +174.3% vs normal; last close ₹4,812.00, +30.1% from the pivot (the same base also meets the flat base rules) | no | short advance, consolidation |
| Double bottom | 2026-03-06 | Breakout on 2026-04-15 over the pivot ₹3,376.40 on volume -8.5% vs normal; last close ₹4,812.00, +42.5% from the pivot | no | clear uptrend, base length, second bottom, breakout volume, consolidation |
| Cup with handle | 2025-11-20 | Breakout on 2026-02-10 over the pivot ₹2,836.60 on volume +24.7% vs normal; last close ₹4,812.00, +69.6% from the pivot | no | vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume, rs in base, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
