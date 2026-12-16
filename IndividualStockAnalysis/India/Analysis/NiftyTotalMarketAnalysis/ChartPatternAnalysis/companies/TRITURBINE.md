# TRITURBINE — Triveni Turbine Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 9 sessions; pivot ₹503.85 is 8.4% above the last close ₹464.65.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/TRITURBINE.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -15.4%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2011-10-28 (15.1 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 2.60x the average day of the 10 weeks before them — heavier — week by week 2.88x → 2.52x → 2.09x (falling), while the price went +2.1%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (695,043 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 2,004,000 | 2.88x | +5.4% |
| 2026-12-11 | 5 | 1,754,148 | 2.52x | -4.1% |
| 2026-12-15 (in progress) | 2 | 1,453,244 | 2.09x | +1.0% |
| **The 3 weeks** | 12 | 1,808,102 | **2.60x** | **+2.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹464.65 | ₹787.60 | ₹428.35 | 41.0% | ₹474.57 | ₹565.79 | 1,019,626 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹519.70 | 2026-11-12 | ₹519.70 |
| cup low −14% ₹445.50 | 2026-11-25 | ₹445.50 |
| Pivot | 2026-12-03 | ₹503.85 |
| Last close | 2026-12-15 | ₹464.65 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 34.0% under the year's high ₹787.60 (2026-05-29) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 21.3% from ₹428.35 (2026-03-23) to ₹519.70 (2026-11-12) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 4.2%; the stock's usual weekly range 7.0%); ranges 10.4%, 6.4%, 4.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-20) traded 28.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 1 such down week(s) (2026-12-11) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 14.3% from the left peak ₹519.70 (2026-11-12) to the low ₹445.50 (2026-11-25) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 14.3% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.3% against the Nifty 500's 1.4% over the same weeks: 10.1x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 4 weekly closes (50.0%) in its lower third (≤ ₹470.23) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.1 months, 2026-11-12 to 2026-12-15 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 9 sessions (1.8 weeks) from 2026-12-03 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹448.35 on 2026-12-09, 2.0% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 117.9% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹448.35 against the base's midpoint ₹482.60 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹448.35 against the 10-week average ₹478.67 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 11.0% from the pivot ₹503.85 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹503.85 is 3.0% below the left peak ₹519.70 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.3% down from the top, 0.4 months from the start (2026-11-12) to the low (2026-11-25) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.6 weeks, 2026-11-12 to 2026-12-15 — a square box (4–7 weeks, 14.3% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-12-11); 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 94 (first third = 100); -10.6% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 42.0% over 28 weeks (2026-05-29 → 2026-12-11) and has improved for 1 weeks since; still 41.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -29.9%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -9.7% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-12 | Right side of the W forming for 23 sessions; pivot ₹503.85 is 8.4% above the last close ₹464.65 | no | clear uptrend, prior uptrend, vs market, base length, rs in base, rs recovery, rs outperform |
| Flat base | 2026-11-12 | Flat base forming for 23 sessions; pivot ₹519.70 is 11.8% above the last close ₹464.65 | no | clear uptrend, prior uptrend, flat length, rs in base, rs recovery, rs outperform |
| Ascending base | 2026-03-27 | Ascending base forming for 178 sessions; pivot ₹532.70 is 14.6% above the last close ₹464.65 | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-04-20 | Breakout on 2026-05-15 over the pivot ₹604.65 on volume +30.1% vs normal; last close ₹464.65, -23.2% from the pivot — since fallen below the base's last low | no | clear uptrend, depth, vs market, rounded, base length, shakeout, upper half, breakout volume, consolidation, rs recovery |
| Saucer with handle | 2025-07-18 | Breakout on 2026-05-15 over the pivot ₹605.95 on volume +30.1% vs normal; last close ₹464.65, -23.3% from the pivot — since fallen below the base's last low | no | clear uptrend, saucer shallow, rounded, vs market, shakeout, upper half, breakout volume, rs recovery |
| Base on top of base | 2026-04-20 | Breakout on 2026-05-15 over the pivot ₹605.95 on volume +30.1% vs normal; last close ₹464.65, -23.3% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows, breakout volume, consolidation, rs recovery |
| Double bottom | 2025-11-11 | Breakout on 2026-04-20 over the pivot ₹554.95 on volume +7698.2% vs normal; last close ₹464.65, -16.3% from the pivot (another base of the same kind, from 2025-07-18, broke out the same day) | no | clear uptrend, prior uptrend, vs market, heavy selling, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
