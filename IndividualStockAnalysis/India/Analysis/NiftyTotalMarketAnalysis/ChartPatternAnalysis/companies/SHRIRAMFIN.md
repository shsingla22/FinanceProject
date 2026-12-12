# SHRIRAMFIN — Shriram Finance Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 10 sessions; pivot ₹1,024.80 is 12.1% above the last close ₹913.85.** Does not qualify — fails vs market, rounded, upper half, above 10wk, handle drop, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/SHRIRAMFIN.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +8.4%, Nifty 500 +2.0%, Nifty 100 +0.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1996-12-11 (30.0 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.73x the average day of the 10 weeks before them — heavier — week by week 2.15x → 1.55x → 1.37x (falling), while the price went -6.0%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (5,566,996 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 11,952,904 | 2.15x | -5.0% |
| 2026-12-04 | 5 | 8,607,684 | 1.55x | -2.1% |
| 2026-12-08 (in progress) | 2 | 7,601,326 | 1.37x | +1.1% |
| **The 3 weeks** | 11 | 9,641,154 | **1.73x** | **-6.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹913.85 | ₹1,153.70 | ₹810.10 | 20.8% | ₹921.19 | ₹989.30 | 6,621,829 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,153.70 | 2026-08-06 | ₹1,153.70 |
| cup low −30% ₹810.10 | 2026-10-28 | ₹810.10 |
| Pivot | 2026-11-25 | ₹1,024.80 |
| Last close | 2026-12-08 | ₹913.85 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 103.7% from ₹566.50 (2025-08-29) to ₹1,153.70 (2026-08-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 3.7%; the stock's usual weekly range 6.2%); ranges 11.5%, 7.2%, 4.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 81.1% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 3 such down week(s) (2026-10-30, 2026-11-27, 2026-12-04) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 29.8% from the left peak ₹1,153.70 (2026-08-06) to the low ₹810.10 (2026-10-28) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 29.8% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 29.8% against the Nifty 500's 9.8% over the same weeks: 3.1x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 3 of the cup's 17 weekly closes (17.6%) in its lower third (≤ ₹924.63) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.1 months, 2026-08-06 to 2026-12-08 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 10 sessions (2.0 weeks) from 2026-11-25 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹888.10 on 2026-12-04, 3.3% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 131.1% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹888.10 against the base's midpoint ₹981.90 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹888.10 against the 10-week average ₹924.31 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 13.3% from the pivot ₹1,024.80 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,024.80 is 11.2% below the left peak ₹1,153.70 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 29.8% down from the top, 2.7 months from the start (2026-08-06) to the low (2026-10-28) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 17.0 weeks, 2026-08-06 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | a head-and-shoulders bottom: shoulders 2026-10-08 ₹917.25 and 2026-11-20 ₹949.10, head 2026-10-28 ₹810.10 | ❌ **fail** |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 91 then 85 (first third = 100); -20.0% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 21.8% over 15 weeks (2026-08-21 → 2026-12-04) and has improved for 1 weeks since; still 21.6% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +1.9%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +0.1% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-02 | Breakout on 2026-08-03 over the pivot ₹1,087.30 on volume +23.0% vs normal; last close ₹913.85, -16.0% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | market new lows, breakout volume |
| Double bottom | 2026-02-26 | Breakout on 2026-07-02 over the pivot ₹1,062.70 on volume -0.6% vs normal; last close ₹913.85, -14.0% from the pivot | no | second bottom, breakout volume |
| Flat base | 2026-04-21 | Breakout on 2026-07-02 over the pivot ₹1,062.70 on volume -0.6% vs normal; last close ₹913.85, -14.0% from the pivot | no | flat depth, breakout volume |
| Double bottom | 2026-04-21 | Breakout on 2026-06-15 over the pivot ₹975.55 on volume +83.8% vs normal; last close ₹913.85, -6.3% from the pivot | no | vs market, base length, second bottom, upper half, above 10wk |
| Base on top of base | 2026-02-12 | Breakout on 2026-02-26 over the pivot ₹1,095.00 on volume -31.8% vs normal; last close ₹913.85, -16.5% from the pivot — since fallen below the base's last low | no | second length, market new lows, breakout volume, consolidation |
| Base on top of base | 2026-01-01 | Breakout on 2026-02-09 over the pivot ₹1,041.50 on volume +14.3% vs normal; last close ₹913.85, -12.3% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | breakout volume |
| Flat base | 2025-11-28 | Breakout on 2025-12-19 over the pivot ₹876.90 on volume +381.7% vs normal; last close ₹913.85, +4.2% from the pivot | no | flat length, consolidation |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
