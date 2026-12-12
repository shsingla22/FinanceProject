# NAVA — Nava Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 18 sessions; pivot ₹597.00 is 10.6% above the last close ₹539.80.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, base length, above 10wk, handle drop, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/NAVA.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +4.0%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1996-04-03 (30.7 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.50x the average day of the 10 weeks before them — lighter — week by week 0.49x → 0.57x → 0.34x (mixed), while the price went -4.3%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (405,417 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 199,806 | 0.49x | -4.5% |
| 2026-12-04 | 5 | 229,096 | 0.57x | +0.7% |
| 2026-12-08 (in progress) | 2 | 138,272 | 0.34x | -0.5% |
| **The 3 weeks** | 11 | 201,932 | **0.50x** | **-4.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹539.80 | ₹739.40 | ₹456.00 | 27.0% | ₹537.25 | ₹565.21 | 377,052 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹583.90 | 2026-10-07 | ₹583.90 |
| cup low −22% ₹456.00 | 2026-10-26 | ₹456.00 |
| Pivot | 2026-11-12 | ₹597.00 |
| Last close | 2026-12-08 | ₹539.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 21.0% under the year's high ₹739.40 (2026-05-11) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 16.4% from ₹501.65 (2025-11-25) to ₹583.90 (2026-10-07) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.0%; the stock's usual weekly range 6.6%); ranges 6.9%, 11.7%, 10.5%, 5.4%, 4.6%, 2.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 52.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 21.9% from the left peak ₹583.90 (2026-10-07) to the low ₹456.00 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 21.9% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 21.9% against the Nifty 500's 3.8% over the same weeks: 5.8x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 1 of the cup's 4 weekly closes (25.0%) in its lower third (≤ ₹498.63) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.0 months, 2026-10-07 to 2026-12-08 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-12 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹520.95 on 2026-11-20, 5.0% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 68.6% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹520.95 against the base's midpoint ₹519.95 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹520.95 against the 10-week average ₹541.81 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 12.7% from the pivot ₹597.00 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹597.00 is -2.2% ABOVE the left peak ₹583.90 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 21.9% down from the top, 0.6 months from the start (2026-10-07) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 8.6 weeks, 2026-10-07 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 94 (first third = 100); -11.5% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 29.6% over 24 weeks (2026-05-08 → 2026-10-23) and has improved for 7 weeks since; still 29.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -7.9%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -4.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-11-12 | Handle forming for 10 sessions; pivot ₹566.40 is 4.9% above the last close ₹539.80 | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, consolidation, rs in base, rs recovery, rs outperform |
| Flat base | 2026-11-12 | Flat base forming for 18 sessions; pivot ₹597.00 is 10.6% above the last close ₹539.80 | no | clear uptrend, flat length, consolidation, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-08-06 | Breakout on 2026-10-06 over the pivot ₹571.75 on volume +100.3% vs normal; last close ₹539.80, -5.6% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, depth, rounded, base length, upper half, above 10wk, rs recovery, rs outperform |
| Double bottom | 2026-08-06 | Breakout on 2026-10-06 over the pivot ₹571.75 on volume +100.3% vs normal; last close ₹539.80, -5.6% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, depth, base length, upper half, above 10wk, rs recovery, rs outperform |
| Flat base | 2026-01-06 | Breakout on 2026-04-17 over the pivot ₹630.00 on volume +8249.2% vs normal; last close ₹539.80, -14.3% from the pivot | no | clear uptrend, flat depth |
| Base on top of base | 2026-02-26 | Breakout on 2026-04-15 over the pivot ₹616.85 on volume +79.4% vs normal; last close ₹539.80, -12.5% from the pivot | no | clear uptrend, on top, rs outperform |
| Double bottom | 2026-01-06 | Breakout on 2026-04-13 over the pivot ₹605.45 on volume +142.7% vs normal; last close ₹539.80, -10.8% from the pivot | no | clear uptrend, vs market, second bottom, rs outperform |
| Double bottom | 2026-02-26 | Breakout on 2026-04-09 over the pivot ₹589.00 on volume +149.7% vs normal; last close ₹539.80, -8.4% from the pivot | no | clear uptrend, base length, rs outperform |
| Cup with handle | 2026-01-06 | Breakout on 2026-02-26 over the pivot ₹589.35 on volume +77.2% vs normal; last close ₹539.80, -8.4% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, no wedge, rs outperform |
| Base on top of base | 2025-12-19 | Breakout on 2026-01-06 over the pivot ₹589.00 on volume +861.7% vs normal; last close ₹539.80, -8.4% from the pivot — since fallen below the base's last low | no | clear uptrend, second length, market new lows, consolidation, rs recovery, rs outperform |
| Cup with handle | 2025-11-03 | Breakout on 2025-12-19 over the pivot ₹574.20 on volume +14.4% vs normal; last close ₹539.80, -6.0% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, shakeout, upper half, above 10wk, breakout volume, consolidation, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
