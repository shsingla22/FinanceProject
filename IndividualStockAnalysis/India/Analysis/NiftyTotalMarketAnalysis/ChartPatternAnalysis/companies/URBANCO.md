# URBANCO — Urban Company Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Saucer with handle: Breakout on 2026-11-30 over the pivot ₹183.97 on volume +440.0% vs normal; last close ₹188.67, +2.6% from the pivot.** Does not qualify — fails saucer shallow, vs market, handle length, upper half, above 10wk, handle drop, rs recovery.

**§11:** +2.5% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/URBANCO.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +39.6%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2025-09-17 (1.2 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"). It made its 52-week low ₹100.70 on 2026-03-04, with the Nifty 500 in a correction, and is +87.4% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 2.23x the average day of the 10 weeks before them — heavier — week by week 1.46x → 3.48x → 0.65x (mixed), while the price went +11.7%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (8,353,395 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 12,165,628 | 1.46x | +3.5% |
| 2026-12-04 | 5 | 29,095,752 | 3.48x | +12.9% |
| 2026-12-08 (in progress) | 2 | 5,464,182 | 0.65x | -4.4% |
| **The 3 weeks** | 11 | 18,642,694 | **2.23x** | **+11.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹188.67 | ₹201.09 | ₹100.70 | 6.2% | ₹166.34 | ₹150.90 | 10,858,655 |

## The pattern: Saucer with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹201.18 | 2025-09-22 | ₹201.18 |
| saucer low −50% ₹100.70 | 2026-03-04 | ₹100.70 |
| Pivot | 2026-09-04 | ₹183.97 |
| Breakout | 2026-11-30 | ₹187.86 |
| Last close | 2026-12-08 | ₹188.67 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | only 3 sessions of history before the left peak | — n/a |
| General · core | Look for at least a 30% increase in the prior uptrend. | only 3 sessions of history before the left peak | — n/a |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | too little history for the stock's usual weekly range | — n/a |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-02-20) traded 22.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 6 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-14, 2026-08-21, 2026-08-28, 2026-11-20); 0 such down week(s) | ✅ pass |
| Saucer · core | A saucer stretches over a longer period of time than a cup (3–6 months). | 14.3 months, 2025-09-22 to 2026-11-30 | ✅ pass |
| Saucer · core | … making the pattern shallower. | 49.9% from the left peak ₹201.18 (2025-09-22) to the low ₹100.70 (2026-03-04) | ❌ **fail** |
| Saucer · core | The bottom of the saucer should be a rounded U rather than a narrow V. | 30 of the saucer's 50 weekly closes (60.0%) in its lower third (≤ ₹134.19) | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 49.9% against the Nifty 500's 7.0% over the same weeks: 7.1x | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 57 sessions (11.4 weeks) from 2026-09-04 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹126.51 on 2026-10-23, 25.4% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 23.8% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹126.51 against the base's midpoint ₹150.94 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹126.51 against the 10-week average ₹162.01 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 31.2% from the pivot ₹183.97 (a big base: up to 15.0% allowed) | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹183.97 is 8.6% below the left peak ₹201.18 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +440.0% against the 50-day average on 2026-11-30 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹187.86, +2.1% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 49.9% down from the top, 5.4 months from the start (2025-09-22) to the low (2026-03-04) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 58.6 weeks, 2025-09-22 to 2026-11-27 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2025-12-19); 6 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2025-12-12, 2026-05-15), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 115 (first third = 100); -3.3% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 20.4% over 7 weeks (2026-09-04 → 2026-10-23) and has improved for 5 weeks since; still 6.2% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-11-27: the stock +41.8%, the Nifty 500 +4.3% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +2.9% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-03 | Breakout on 2026-08-21 over the pivot ₹152.21 on volume +885.0% vs normal; last close ₹188.67, +24.0% from the pivot (the same base also meets the ascending base rules) (another base of the same kind, from 2026-04-30, broke out the same day) | no | clear uptrend, second length, market new lows, consolidation |
| Cup with handle | 2026-05-05 | Breakout on 2026-08-03 over the pivot ₹140.23 on volume +2737.5% vs normal; last close ₹188.67, +34.5% from the pivot | no | clear uptrend, vs market, upper half, above 10wk, rs recovery |
| Flat base | 2026-06-22 | Breakout on 2026-08-03 over the pivot ₹140.23 on volume +2737.5% vs normal; last close ₹188.67, +34.5% from the pivot | no | clear uptrend, rs in base, rs recovery |
| Cup with handle | 2026-01-05 | Breakout on 2026-04-10 over the pivot ₹131.44 on volume +67.8% vs normal; last close ₹188.67, +43.5% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, upper half, above 10wk, no wedge, handle drop, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
