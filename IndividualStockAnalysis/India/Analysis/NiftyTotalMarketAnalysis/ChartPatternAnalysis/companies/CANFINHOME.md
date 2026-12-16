# CANFINHOME — Can Fin Homes Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 16 sessions; pivot ₹808.85 is 6.1% above the last close ₹762.65.** Does not qualify — fails clear uptrend, prior uptrend, upper half, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/CANFINHOME.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -15.9%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-05-10 (31.6 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.56x the average day of the 10 weeks before them — lighter — week by week 0.74x → 0.49x → 0.24x (falling), while the price went -4.1%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (282,796 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 210,557 | 0.74x | -2.4% |
| 2026-12-11 | 5 | 139,662 | 0.49x | -1.5% |
| 2026-12-15 (in progress) | 2 | 68,685 | 0.24x | -0.2% |
| **The 3 weeks** | 12 | 157,372 | **0.56x** | **-4.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹762.65 | ₹971.50 | ₹693.00 | 21.5% | ₹757.26 | ₹800.52 | 253,145 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹852.35 | 2026-08-21 | ₹852.35 |
| cup low −19% ₹693.00 | 2026-10-23 | ₹693.00 |
| Pivot | 2026-11-23 | ₹808.85 |
| Last close | 2026-12-15 | ₹762.65 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 12.3% under the year's high ₹971.50 (2025-12-26) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 20.3% from ₹708.60 (2025-08-29) to ₹852.35 (2026-08-21) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 6 (range ≤ 3.7%; the stock's usual weekly range 6.2%); ranges 6.8%, 3.5%, 5.4%, 3.5%, 5.0%, 1.9% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 36.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 18.7% from the left peak ₹852.35 (2026-08-21) to the low ₹693.00 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 18.7% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 18.7% against the Nifty 500's 9.2% over the same weeks: 2.0x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 5 of the cup's 12 weekly closes (41.7%) in its lower third (≤ ₹746.12) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 3.8 months, 2026-08-21 to 2026-12-15 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 16 sessions (3.2 weeks) from 2026-11-23 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹753.15 on 2026-12-11, 1.7% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 38.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹753.15 against the base's midpoint ₹772.67 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹753.15 against the 10-week average ₹752.81 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 6.9% from the pivot ₹808.85 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹808.85 is 5.1% below the left peak ₹852.35 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 18.7% down from the top, 2.1 months from the start (2026-08-21) to the low (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 15.8 weeks, 2026-08-21 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-01), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 94 (first third = 100); -10.7% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 21.8% over 34 weeks (2026-04-24 → 2026-12-15) and has improved for 0 weeks since; still 21.8% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -11.8%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -3.0% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-12 | Second base forming for 23 sessions; pivot ₹808.85 is 6.1% above the last close ₹762.65 (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows, rs recovery, rs outperform |
| Flat base | 2026-10-13 | Breakout on 2026-11-08 over the pivot ₹761.50 on volume -81.4% vs normal; last close ₹762.65, +0.2% from the pivot | no | clear uptrend, prior uptrend, flat length, breakout volume, consolidation, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-04-27 | Breakout on 2026-07-03 over the pivot ₹898.75 on volume +180.2% vs normal; last close ₹762.65, -15.1% from the pivot — since fallen below the base's last low | no | vs market, rounded, base length, upper half, above 10wk, rs outperform |
| Double bottom | 2026-04-27 | Breakout on 2026-07-03 over the pivot ₹898.75 on volume +180.2% vs normal; last close ₹762.65, -15.1% from the pivot — since fallen below the base's last low | no | vs market, base length, second bottom, upper half, above 10wk, rs outperform |
| Ascending base | 2026-03-12 | Breakout on 2026-04-22 over the pivot ₹888.15 on volume +54.3% vs normal; last close ₹762.65, -14.1% from the pivot — since fallen below the base's last low | no | three pullbacks, higher lows, market pullbacks |
| Base on top of base | 2025-11-11 | Breakout on 2025-12-19 over the pivot ₹933.00 on volume -1.9% vs normal; last close ₹762.65, -18.3% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, market new lows, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
