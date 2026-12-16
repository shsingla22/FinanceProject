# HSCL — Himadri Speciality Chemical Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 6 sessions; pivot ₹639.40 is 8.6% above the last close ₹588.95.** Does not qualify — fails clear uptrend, vs market, rounded, shakeout, upper half, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/HSCL.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +28.8%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2007-03-02 (19.8 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 2.41x the average day of the 10 weeks before them — heavier — week by week 0.46x → 5.07x → 0.62x (mixed), while the price went +7.2%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,960,336 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 898,331 | 0.46x | -1.8% |
| 2026-12-11 | 5 | 9,940,196 | 5.07x | +11.2% |
| 2026-12-15 (in progress) | 2 | 1,224,566 | 0.62x | -1.8% |
| **The 3 weeks** | 12 | 4,720,147 | **2.41x** | **+7.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹588.95 | ₹819.50 | ₹421.00 | 28.1% | ₹563.69 | ₹648.57 | 2,632,802 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹692.80 | 2026-09-21 | ₹692.80 |
| cup low −30% ₹484.15 | 2026-10-26 | ₹484.15 |
| Pivot | 2026-12-08 | ₹639.40 |
| Last close | 2026-12-15 | ₹588.95 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 15.5% under the year's high ₹819.50 (2026-07-21) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 65.5% from ₹418.50 (2025-11-24) to ₹692.80 (2026-09-21) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 4.7%; the stock's usual weekly range 7.8%); ranges 15.9%, 3.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-04) traded 36.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-11); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 30.1% from the left peak ₹692.80 (2026-09-21) to the low ₹484.15 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 30.1% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 30.1% against the Nifty 500's 6.6% over the same weeks: 4.6x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 4 of the cup's 12 weekly closes (33.3%) in its lower third (≤ ₹553.70) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.8 months, 2026-09-21 to 2026-12-15 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 6 sessions (1.2 weeks) from 2026-12-08 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹586.10 on 2026-12-15, -4.0% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 106.8% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹586.10 against the base's midpoint ₹588.47 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹586.10 against the 10-week average ₹563.69 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 8.3% from the pivot ₹639.40 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹639.40 is 7.7% below the left peak ₹692.80 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 30.1% down from the top, 1.1 months from the start (2026-09-21) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 11.8 weeks, 2026-09-21 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 83 then 82 (first third = 100); -19.0% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 34.9% over 19 weeks (2026-07-24 → 2026-12-04) and has improved for 2 weeks since; still 29.4% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -12.0%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -0.8% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-11 | Breakout on 2026-12-08 over the pivot ₹586.45 on volume +1977.4% vs normal; last close ₹588.95, +0.4% from the pivot | no | clear uptrend, flat length, consolidation, rs recovery, rs outperform |
| Cup with handle | 2026-06-18 | Breakout on 2026-07-16 over the pivot ₹693.90 on volume +128.8% vs normal; last close ₹588.95, -15.1% from the pivot — since fallen below the base's last low | no | vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, consolidation |
| Double bottom | 2026-06-18 | Breakout on 2026-07-16 over the pivot ₹693.90 on volume +128.8% vs normal; last close ₹588.95, -15.1% from the pivot | no | depth, vs market, base length, consolidation |
| Base on top of base | 2026-06-05 | Breakout on 2026-07-16 over the pivot ₹718.00 on volume +128.8% vs normal; last close ₹588.95, -18.0% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | market new lows, rs in base |
| Base on top of base | 2026-04-24 | Breakout on 2026-06-05 over the pivot ₹654.45 on volume +161.5% vs normal; last close ₹588.95, -10.0% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, short advance, market new lows |
| Ascending base | 2026-03-25 | Breakout on 2026-04-30 over the pivot ₹605.00 on volume +181.9% vs normal; last close ₹588.95, -2.7% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks |
| Base on top of base | 2026-02-20 | Breakout on 2026-04-21 over the pivot ₹498.00 on volume +197.1% vs normal; last close ₹588.95, +18.3% from the pivot (another base of the same kind, from 2025-12-22, broke out the same day) | no | clear uptrend, on top |
| Double bottom | 2026-02-23 | Breakout on 2026-04-15 over the pivot ₹471.00 on volume +53.1% vs normal; last close ₹588.95, +25.0% from the pivot | no | clear uptrend, base length |
| Double bottom | 2026-01-05 | Breakout on 2026-02-20 over the pivot ₹482.50 on volume +163.0% vs normal; last close ₹588.95, +22.1% from the pivot | no | clear uptrend, depth, base length, rs recovery, rs outperform |
| Double bottom | 2025-09-10 | Breakout on 2026-01-05 over the pivot ₹487.80 on volume -23.2% vs normal; last close ₹588.95, +20.7% from the pivot | no | clear uptrend, depth, vs market, second bottom, breakout volume, three bottoms, rs recovery, rs outperform |
| Cup with handle | 2025-10-30 | Breakout on 2025-12-22 over the pivot ₹483.00 on volume -25.8% vs normal; last close ₹588.95, +21.9% from the pivot | no | clear uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
