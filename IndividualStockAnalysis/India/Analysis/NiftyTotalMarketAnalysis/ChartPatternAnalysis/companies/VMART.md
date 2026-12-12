# VMART — V-Mart Retail Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-12-02 over the pivot ₹805.00 on volume +92.7% vs normal; last close ₹790.15, -1.8% from the pivot.** Does not qualify — fails vs market, rounded, base length, shakeout, upper half, above 10wk, rs in base, rs recovery.

**§11:** -1.8% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/VMART.png)

**The market around it.** It ranks 762 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +0.6%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2013-02-20 (13.8 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"). It made its 52-week low ₹457.90 on 2026-03-30, with the Nifty 500 in a correction, and is +72.6% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.80x the average day of the 10 weeks before them — about the same — week by week 0.35x → 1.21x → 0.66x (mixed), while the price went +3.9%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (84,550 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 29,298 | 0.35x | +1.7% |
| 2026-12-04 | 5 | 102,560 | 1.21x | +4.7% |
| 2026-12-08 (in progress) | 2 | 55,444 | 0.66x | -2.5% |
| **The 3 weeks** | 11 | 67,353 | **0.80x** | **+3.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹790.15 | ₹868.90 | ₹457.90 | 9.1% | ₹779.30 | ₹769.49 | 76,923 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹847.70 | 2026-10-09 | ₹847.70 |
| cup low −19% ₹683.30 | 2026-11-04 | ₹683.30 |
| Pivot | 2026-11-16 | ₹805.00 |
| Breakout | 2026-12-02 | ₹816.10 |
| Last close | 2026-12-08 | ₹790.15 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 4.5% under the year's high ₹888.00 (2025-10-14); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 85.1% from ₹457.90 (2026-03-30) to ₹847.70 (2026-10-09) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 4.4%; the stock's usual weekly range 7.4%); ranges 15.0%, 5.0%, 7.2%, 5.2%, 7.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 68.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 19.4% from the left peak ₹847.70 (2026-10-09) to the low ₹683.30 (2026-11-04) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 19.4% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 19.4% against the Nifty 500's 3.8% over the same weeks: 5.1x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 0 of the cup's 5 weekly closes (0.0%) in its lower third (≤ ₹738.10) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.8 months, 2026-10-09 to 2026-12-02 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 11 sessions (2.2 weeks) from 2026-11-16 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹754.10 on 2026-11-23, -0.5% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 34.5% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹754.10 against the base's midpoint ₹765.50 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹754.10 against the 10-week average ₹768.40 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 6.3% from the pivot ₹805.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹805.00 is 5.0% below the left peak ₹847.70 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +92.7% against the 50-day average on 2026-12-02 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹816.10, +1.4% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 19.4% down from the top, 0.9 months from the start (2026-10-09) to the low (2026-11-04) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 7.2 weeks, 2026-10-09 to 2026-12-01 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-30), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 90 then 88 (first third = 100); -13.5% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 16.0% over 6 weeks (2026-10-09 → 2026-11-20) and has improved for 2 weeks since; still 13.5% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-01: the stock +16.0%, the Nifty 500 +8.1% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -10.3% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Saucer with handle | 2025-11-13 | Breakout on 2026-08-21 over the pivot ₹824.45 on volume +265.5% vs normal; last close ₹790.15, -4.2% from the pivot | no | clear uptrend, saucer shallow, rounded, vs market, handle length, above 10wk, no wedge, handle drop |
| Base on top of base | 2026-06-19 | Breakout on 2026-08-21 over the pivot ₹824.45 on volume +265.5% vs normal; last close ₹790.15, -4.2% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Base on top of base | 2026-05-08 | Breakout on 2026-06-12 over the pivot ₹708.65 on volume -93.9% vs normal; last close ₹790.15, +11.5% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows, breakout volume, rs recovery, rs outperform |
| Cup with handle | 2026-02-11 | Breakout on 2026-05-07 over the pivot ₹661.00 on volume -69.3% vs normal; last close ₹790.15, +19.5% from the pivot | no | clear uptrend, prior uptrend, shakeout, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
