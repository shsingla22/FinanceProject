# BALKRISIND — Balkrishna Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 6 sessions; pivot ₹2,458.40 is 5.0% above the last close ₹2,340.40.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, shakeout, rs recovery.

![weekly chart with the general market](../charts/BALKRISIND.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -4.3%, Nifty 500 +2.0%, Nifty Midcap 150 +2.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2006-01-27 (20.9 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.69x the average day of the 10 weeks before them — lighter — week by week 0.53x → 0.91x → 0.48x (mixed), while the price went -1.0%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (217,090 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 115,410 | 0.53x | -0.1% |
| 2026-12-04 | 5 | 197,117 | 0.91x | -0.2% |
| 2026-12-08 (in progress) | 2 | 104,276 | 0.48x | -0.7% |
| **The 3 weeks** | 11 | 150,525 | **0.69x** | **-1.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,340.40 | ₹2,775.00 | ₹1,964.70 | 15.7% | ₹2,232.49 | ₹2,230.03 | 204,469 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹2,558.00 | 2026-08-05 | ₹2,558.00 |
| cup low −23% ₹1,964.70 | 2026-10-13 | ₹1,964.70 |
| Pivot | 2026-12-01 | ₹2,458.40 |
| Last close | 2026-12-08 | ₹2,340.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 7.8% under the year's high ₹2,775.00 (2026-02-10); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 29.8% from ₹1,970.00 (2026-06-11) to ₹2,558.00 (2026-08-05) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 3.7%; the stock's usual weekly range 6.2%); ranges 15.2%, 5.9%, 4.6%, 3.0%, 7.3%, 2.1% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-01) traded 40.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 23.2% from the left peak ₹2,558.00 (2026-08-05) to the low ₹1,964.70 (2026-10-13) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 23.2% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 23.2% against the Nifty 500's 9.0% over the same weeks: 2.6x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 5 of the cup's 14 weekly closes (35.7%) in its lower third (≤ ₹2,162.47) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.1 months, 2026-08-05 to 2026-12-08 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 6 sessions (1.2 weeks) from 2026-12-01 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹2,285.50 on 2026-12-03, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 61.5% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹2,285.50 against the base's midpoint ₹2,261.35 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹2,285.50 against the 10-week average ₹2,202.56 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 7.0% from the pivot ₹2,458.40 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹2,458.40 is 3.9% below the left peak ₹2,558.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 23.2% down from the top, 2.3 months from the start (2026-08-05) to the low (2026-10-13) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 17.2 weeks, 2026-08-05 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-09-04); 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-09-18), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 99 (first third = 100); -7.4% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 23.9% over 24 weeks (2026-02-06 → 2026-07-24) and has improved for 20 weeks since; still 16.5% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +11.7%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +1.8% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-02-10 | Right side of the W forming for 204 sessions; pivot ₹2,458.40 is 5.0% above the last close ₹2,340.40 | no | clear uptrend, prior uptrend, base length, shakeout, upper half, heavy selling, rs in base, rs recovery |
| Flat base | 2026-11-08 | Flat base forming for 21 sessions; pivot ₹2,458.40 is 5.0% above the last close ₹2,340.40 | no | clear uptrend, prior uptrend, flat length, rs in base, rs recovery |
| Base on top of base | 2026-07-31 | Second base forming for 89 sessions; pivot ₹2,558.00 is 9.3% above the last close ₹2,340.40 | no | clear uptrend, prior uptrend, on top, rs recovery |
| Double bottom | 2026-04-17 | Breakout on 2026-07-31 over the pivot ₹2,351.50 on volume +1087.1% vs normal; last close ₹2,340.40, -0.5% from the pivot | no | clear uptrend, prior uptrend, vs market, second bottom, handle length, upper half, above 10wk, handle drop, rs in base, rs recovery, rs outperform |
| Flat base | 2026-04-17 | Breakout on 2026-07-31 over the pivot ₹2,365.00 on volume +1087.1% vs normal; last close ₹2,340.40, -1.0% from the pivot | no | clear uptrend, prior uptrend, flat depth, three bottoms, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-05-29 | Breakout on 2026-07-30 over the pivot ₹2,287.00 on volume +1965.8% vs normal; last close ₹2,340.40, +2.3% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop, rs recovery, rs outperform |
| Double bottom | 2026-05-29 | Breakout on 2026-07-30 over the pivot ₹2,287.00 on volume +1965.8% vs normal; last close ₹2,340.40, +2.3% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, rs recovery, rs outperform |
| Double bottom | 2025-07-22 | Breakout on 2026-02-03 over the pivot ₹2,475.00 on volume +1194.9% vs normal; last close ₹2,340.40, -5.4% from the pivot | no | clear uptrend, vs market, base length, upper half, above 10wk, rs recovery, rs outperform |
| Base on top of base | 2025-12-02 | Breakout on 2026-02-03 over the pivot ₹2,475.00 on volume +1194.9% vs normal; last close ₹2,340.40, -5.4% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
