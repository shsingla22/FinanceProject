# NHPC — NHPC Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 28 sessions; pivot ₹83.53 is 9.6% above the last close ₹76.21.** Does not qualify — fails clear uptrend, prior uptrend, rounded, upper half, above 10wk, rs outperform.

![weekly chart with the general market](../charts/NHPC.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -0.3%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2009-09-01 (17.3 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.92x the average day of the 10 weeks before them — about the same — week by week 1.45x → 0.60x → 0.41x (falling), while the price went +0.7%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (11,759,391 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 17,084,684 | 1.45x | +3.6% |
| 2026-12-11 | 5 | 7,003,364 | 0.60x | -1.6% |
| 2026-12-15 (in progress) | 2 | 4,801,268 | 0.41x | -1.1% |
| **The 3 weeks** | 12 | 10,836,898 | **0.92x** | **+0.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹76.21 | ₹86.83 | ₹68.79 | 12.2% | ₹75.98 | ₹76.51 | 11,990,674 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹83.00 | 2026-07-21 | ₹83.00 |
| cup low −17% ₹68.79 | 2026-10-26 | ₹68.79 |
| Pivot | 2026-11-05 | ₹83.53 |
| Last close | 2026-12-15 | ₹76.21 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 7.5% under the year's high ₹89.75 (2025-07-14); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 15.9% from ₹71.62 (2026-03-04) to ₹83.00 (2026-07-21) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 2.9%; the stock's usual weekly range 4.9%); ranges 7.6%, 4.2%, 3.0%, 5.8%, 4.0%, 2.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-09) traded 52.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-12-04); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 17.1% from the left peak ₹83.00 (2026-07-21) to the low ₹68.79 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 17.1% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 17.1% against the Nifty 500's 10.0% over the same weeks: 1.7x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 4 of the cup's 15 weekly closes (26.7%) in its lower third (≤ ₹73.53) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.8 months, 2026-07-21 to 2026-12-15 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 28 sessions (5.6 weeks) from 2026-11-05 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹73.56 on 2026-11-18, 6.7% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 51.5% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹73.56 against the base's midpoint ₹75.90 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹73.56 against the 10-week average ₹74.80 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 11.9% from the pivot ₹83.53 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹83.53 is -0.6% ABOVE the left peak ₹83.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 17.1% down from the top, 3.2 months from the start (2026-07-21) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 20.4 weeks, 2026-07-21 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-01), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 101 then 98 (first third = 100); -9.1% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 14.1% under its 52-week high (2026-04-30) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +2.0%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -8.7% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-11-05 | Handle forming for 11 sessions; pivot ₹80.35 is 5.4% above the last close ₹76.21 | no | clear uptrend, prior uptrend, depth, vs market, base length, upper half, rs in base, rs outperform |
| Base on top of base | 2026-11-05 | Second base forming for 28 sessions; pivot ₹83.53 is 9.6% above the last close ₹76.21 (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows, rs in base, rs outperform |
| Double bottom | 2026-07-21 | Breakout on 2026-11-02 over the pivot ₹77.89 on volume +18.9% vs normal; last close ₹76.21, -2.2% from the pivot | no | clear uptrend, prior uptrend, second bottom, breakout volume, rs outperform |
| Double bottom | 2026-09-09 | Breakout on 2026-10-28 over the pivot ₹73.80 on volume -5.9% vs normal; last close ₹76.21, +3.3% from the pivot | no | clear uptrend, prior uptrend, depth, base length, breakout volume, rs outperform |
| Double bottom | 2026-01-05 | Breakout on 2026-04-15 over the pivot ₹80.50 on volume +50.2% vs normal; last close ₹76.21, -5.3% from the pivot | no | clear uptrend, prior uptrend, rs recovery, rs outperform |
| Double bottom | 2025-09-19 | Breakout on 2026-01-02 over the pivot ₹82.85 on volume +251.3% vs normal; last close ₹76.21, -8.0% from the pivot | no | prior uptrend, vs market, second bottom, rs in base, rs recovery, rs outperform |
| Flat base | 2025-12-10 | Breakout on 2026-01-02 over the pivot ₹80.23 on volume +251.3% vs normal; last close ₹76.21, -5.0% from the pivot | no | clear uptrend, prior uptrend, flat length, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
