# DLF — DLF Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-10-29 over the pivot ₹685.85 on volume -4.5% vs normal; last close ₹803.55, +17.2% from the pivot.** Does not qualify — fails clear uptrend, depth, rounded, upper half, above 10wk, breakout volume.

**§11:** +17.2% from the pivot, its RS line at a 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/DLF.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +12.8%, Nifty 500 +2.0%, Nifty 100 +0.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2007-07-05 (19.4 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.84x the average day of the 10 weeks before them — about the same — week by week 1.05x → 0.76x → 0.62x (falling), while the price went +2.4%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (3,385,369 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 3,565,218 | 1.05x | +2.6% |
| 2026-12-04 | 5 | 2,586,192 | 0.76x | -0.8% |
| 2026-12-08 (in progress) | 2 | 2,084,300 | 0.62x | +0.6% |
| **The 3 weeks** | 11 | 2,850,949 | **0.84x** | **+2.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹803.55 | ₹816.00 | ₹489.40 | 1.5% | ₹736.99 | ₹675.63 | 3,212,296 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹692.00 | 2026-07-10 | ₹692.00 |
| cup low −12% ₹611.50 | 2026-09-16 | ₹611.50 |
| Pivot | 2026-10-19 | ₹685.85 |
| Breakout | 2026-10-29 | ₹694.35 |
| Last close | 2026-12-08 | ₹803.55 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 19.2% under the year's high ₹856.45 (2025-07-22) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 41.4% from ₹489.40 (2026-04-02) to ₹692.00 (2026-07-10) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.2%; the stock's usual weekly range 5.3%); ranges 5.8%, 4.5%, 6.5%, 5.6%, 5.8%, 7.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-18) traded 61.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 11.6% from the left peak ₹692.00 (2026-07-10) to the low ₹611.50 (2026-09-16) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 11.6% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 11.6% against the Nifty 500's 5.6% over the same weeks: 2.1x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 0 of the cup's 11 weekly closes (0.0%) in its lower third (≤ ₹638.33) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 3.6 months, 2026-07-10 to 2026-10-29 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 7 sessions (1.4 weeks) from 2026-10-19 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹647.60 on 2026-10-23, 1.1% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 61.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹647.60 against the base's midpoint ₹651.75 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹647.60 against the 10-week average ₹665.06 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 5.6% from the pivot ₹685.85 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹685.85 is 0.9% below the left peak ₹692.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | -4.5% against the 50-day average on 2026-10-29 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹694.35, +1.2% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 11.6% down from the top, 2.2 months from the start (2026-07-10) to the low (2026-09-16) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 15.2 weeks, 2026-07-10 to 2026-10-28 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-07-10, 2026-09-11), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 102 then 107 (first third = 100); +4.4% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 22.9% over 20 weeks (2025-11-07 → 2026-03-27) and has improved for 31 weeks since; still 5.0% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-10-28: the stock +12.5%, the Nifty 500 -4.8% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +8.7% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-07-10 | Breakout on 2026-10-29 over the pivot ₹685.85 on volume -4.5% vs normal; last close ₹803.55, +17.2% from the pivot | no | clear uptrend, depth, upper half, above 10wk, breakout volume |
| Base on top of base | 2026-07-10 | Breakout on 2026-10-29 over the pivot ₹692.00 on volume -4.5% vs normal; last close ₹803.55, +16.1% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, breakout volume |
| Base on top of base | 2026-05-07 | Breakout on 2026-06-16 over the pivot ₹620.30 on volume +33.8% vs normal; last close ₹803.55, +29.5% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows, breakout volume, rs recovery, rs outperform |
| Ascending base | 2026-03-18 | Breakout on 2026-06-16 over the pivot ₹620.00 on volume +33.8% vs normal; last close ₹803.55, +29.6% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, breakout volume, rs recovery, rs outperform |
| Cup with handle | 2026-05-07 | Breakout on 2026-06-15 over the pivot ₹607.90 on volume +157.3% vs normal; last close ₹803.55, +32.2% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk, rs recovery, rs outperform |
| Double bottom | 2026-05-07 | Breakout on 2026-06-15 over the pivot ₹607.90 on volume +157.3% vs normal; last close ₹803.55, +32.2% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, base length, rs recovery, rs outperform |
| Cup with handle | 2026-02-10 | Breakout on 2026-05-07 over the pivot ₹614.80 on volume -28.2% vs normal; last close ₹803.55, +30.7% from the pivot | no | clear uptrend, prior uptrend, upper half, no wedge, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
