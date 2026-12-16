# SAGILITY — Sagility Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 5 sessions; pivot ₹47.36 is 6.6% above the last close ₹44.42.** Does not qualify — fails clear uptrend, depth, vs market, rounded, base length, upper half, above 10wk, rs in base.

![weekly chart with the general market](../charts/SAGILITY.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -10.0%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2024-11-12 (2.1 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.53x the average day of the 10 weeks before them — lighter — week by week 0.39x → 0.71x → 0.42x (mixed), while the price went -4.7%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (41,648,187 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 16,327,030 | 0.39x | -3.2% |
| 2026-12-11 | 5 | 29,565,069 | 0.71x | -1.0% |
| 2026-12-15 (in progress) | 2 | 17,473,420 | 0.42x | -0.6% |
| **The 3 weeks** | 12 | 22,033,944 | **0.53x** | **-4.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹44.42 | ₹54.30 | ₹35.83 | 18.2% | ₹44.54 | ₹43.37 | 42,323,072 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹47.00 | 2026-10-23 | ₹47.00 |
| cup low −11% ₹41.75 | 2026-10-30 | ₹41.75 |
| Pivot | 2026-12-09 | ₹47.36 |
| Last close | 2026-12-15 | ₹44.42 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 18.8% under the year's high ₹57.89 (2025-10-30) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 31.2% from ₹35.83 (2026-03-23) to ₹47.00 (2026-10-23) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 4.1%; the stock's usual weekly range 6.9%); ranges 4.3%, 6.6%, 3.9%, 7.7%, 7.4%, 3.0% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-20) traded 73.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-10-30) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 11.2% from the left peak ₹47.00 (2026-10-23) to the low ₹41.75 (2026-10-30) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 11.2% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 11.2% against the Nifty 500's 0.2% over the same weeks: 53.7x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 1 of the cup's 4 weekly closes (25.0%) in its lower third (≤ ₹43.50) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.7 months, 2026-10-23 to 2026-12-15 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-12-09 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹43.80 on 2026-12-14, 0.5% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 47.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹43.80 against the base's midpoint ₹44.38 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹43.80 against the 10-week average ₹44.52 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 7.5% from the pivot ₹47.36 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹47.36 is -0.8% ABOVE the left peak ₹47.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 11.2% down from the top, 0.2 months from the start (2026-10-23) to the low (2026-10-30) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 7.4 weeks, 2026-10-23 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-10-30); 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 95 (first third = 100); -11.0% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 25.0% over 21 weeks (2026-01-23 → 2026-06-19) and has improved for 26 weeks since; still 19.4% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +11.1%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -1.8% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-31 | Second base forming for 73 sessions; pivot ₹47.49 is 6.9% above the last close ₹44.42 (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, rs in base |
| Base on top of base | 2026-11-23 | Second base forming for 16 sessions; pivot ₹47.36 is 6.6% above the last close ₹44.42 | no | clear uptrend, second length, market new lows, consolidation, rs in base |
| Double bottom | 2026-08-31 | Breakout on 2026-12-08 over the pivot ₹46.70 on volume -56.2% vs normal; last close ₹44.42, -4.9% from the pivot | no | clear uptrend, depth, breakout volume, three bottoms, rs in base |
| Double bottom | 2026-10-23 | Breakout on 2026-11-20 over the pivot ₹45.16 on volume +13.5% vs normal; last close ₹44.42, -1.6% from the pivot | no | clear uptrend, depth, vs market, base length, second bottom, breakout volume |
| Base on top of base | 2026-07-30 | Breakout on 2026-08-28 over the pivot ₹46.24 on volume +133.8% vs normal; last close ₹44.42, -3.9% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows, rs recovery, rs outperform |
| Base on top of base | 2026-05-08 | Breakout on 2026-07-30 over the pivot ₹45.40 on volume +143.6% vs normal; last close ₹44.42, -2.2% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top, market new lows, rs recovery, rs outperform |
| Base on top of base | 2026-07-10 | Breakout on 2026-07-27 over the pivot ₹42.99 on volume +500.1% vs normal; last close ₹44.42, +3.3% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-05-11 | Breakout on 2026-07-10 over the pivot ₹42.30 on volume +142.2% vs normal; last close ₹44.42, +5.0% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, shakeout, upper half, above 10wk, rs in base, rs recovery, rs outperform |
| Flat base | 2026-04-08 | Breakout on 2026-05-08 over the pivot ₹43.78 on volume +59.6% vs normal; last close ₹44.42, +1.5% from the pivot | no | clear uptrend, prior uptrend, flat length, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
