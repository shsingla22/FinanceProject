# ONGC — Oil & Natural Gas Corporation Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 20 sessions; pivot ₹236.78 is 5.2% above the last close ₹225.00.** Does not qualify — fails clear uptrend, prior uptrend, rounded, upper half, above 10wk, rs recovery, rs outperform.

![weekly chart with the general market](../charts/ONGC.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -7.6%, Nifty 500 +2.0%, Nifty 100 +0.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-07-19 (31.4 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.03x the average day of the 10 weeks before them — about the same — week by week 1.12x → 1.05x → 0.81x (falling), while the price went +0.7%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (12,067,776 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 13,500,409 | 1.12x | +0.4% |
| 2026-12-04 | 5 | 12,666,976 | 1.05x | -1.0% |
| 2026-12-08 (in progress) | 2 | 9,826,693 | 0.81x | +1.3% |
| **The 3 weeks** | 11 | 12,453,627 | **1.03x** | **+0.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹225.00 | ₹307.50 | ₹218.53 | 26.8% | ₹225.09 | ₹237.33 | 12,448,772 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹254.20 | 2026-07-23 | ₹254.20 |
| cup low −14% ₹218.53 | 2026-10-08 | ₹218.53 |
| Pivot | 2026-11-09 | ₹236.78 |
| Last close | 2026-12-08 | ₹225.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 17.3% under the year's high ₹307.50 (2026-04-29) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 11.7% from ₹227.65 (2026-06-30) to ₹254.20 (2026-07-23) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 5 (range ≤ 2.3%; the stock's usual weekly range 3.8%); ranges 5.7%, 2.3%, 2.4%, 2.5%, 2.1% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 63.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 1 such down week(s) (2026-11-13) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 14.0% from the left peak ₹254.20 (2026-07-23) to the low ₹218.53 (2026-10-08) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 14.0% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.0% against the Nifty 500's 9.2% over the same weeks: 1.5x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 6 of the cup's 17 weekly closes (35.3%) in its lower third (≤ ₹230.42) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.5 months, 2026-07-23 to 2026-12-08 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 20 sessions (4.0 weeks) from 2026-11-09 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹219.60 on 2026-11-25, 2.0% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 83.0% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹219.60 against the base's midpoint ₹236.37 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹219.60 against the 10-week average ₹225.97 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 7.3% from the pivot ₹236.78 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹236.78 is 6.9% below the left peak ₹254.20 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.0% down from the top, 2.5 months from the start (2026-07-23) to the low (2026-10-08) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 19.0 weeks, 2026-07-23 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-01), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 101 then 94 (first third = 100); -14.7% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 32.7% over 35 weeks (2026-04-02 → 2026-12-04) and has improved for 1 weeks since; still 32.5% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -15.0%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -10.0% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-07-23 | Right side of the W forming for 95 sessions; pivot ₹236.78 is 5.2% above the last close ₹225.00 (another base of the same kind, from 2026-09-11, forming too) | no | clear uptrend, prior uptrend, second bottom, upper half, above 10wk, rs recovery, rs outperform |
| Flat base | 2026-07-23 | Flat base forming for 95 sessions; pivot ₹254.20 is 13.0% above the last close ₹225.00 | no | clear uptrend, prior uptrend, rs recovery, rs outperform |
| Cup with handle | 2026-03-02 | Breakout on 2026-04-28 over the pivot ₹293.00 on volume +117.0% vs normal; last close ₹225.00, -23.2% from the pivot — since fallen below the base's last low | no | depth, rounded, base length, upper half, above 10wk |
| Base on top of base | 2026-01-29 | Breakout on 2026-04-28 over the pivot ₹293.00 on volume +117.0% vs normal; last close ₹225.00, -23.2% from the pivot — since fallen below the base's last low (the same base also meets the ascending base and flat base rules) | no | prior uptrend |
| Base on top of base | 2025-10-24 | Breakout on 2026-01-28 over the pivot ₹258.50 on volume +745.7% vs normal; last close ₹225.00, -13.0% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, rs recovery |
| Cup with handle | 2025-11-03 | Breakout on 2026-01-14 over the pivot ₹246.80 on volume +294.0% vs normal; last close ₹225.00, -8.8% from the pivot — since fallen below the base's last low | no | prior uptrend, depth, vs market, base length, upper half, above 10wk, rs recovery, rs outperform |
| Double bottom | 2025-11-03 | Breakout on 2026-01-14 over the pivot ₹246.80 on volume +294.0% vs normal; last close ₹225.00, -8.8% from the pivot | no | prior uptrend, depth, vs market, base length, second bottom, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
