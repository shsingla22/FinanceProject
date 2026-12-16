# SUNDARMFIN — Sundaram Finance Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 12 sessions; pivot ₹4,440.90 is 5.4% above the last close ₹4,214.50.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, shakeout, upper half, above 10wk, no wedge, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/SUNDARMFIN.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -10.8%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1998-01-07 (28.9 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.68x the average day of the 10 weeks before them — heavier — week by week 2.52x → 1.21x → 0.75x (falling), while the price went +1.0%: **heavier volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (55,115 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 138,963 | 2.52x | -0.5% |
| 2026-12-11 | 5 | 66,957 | 1.21x | +2.1% |
| 2026-12-15 (in progress) | 2 | 41,523 | 0.75x | -0.6% |
| **The 3 weeks** | 12 | 92,720 | **1.68x** | **+1.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹4,214.50 | ₹5,642.00 | ₹3,816.00 | 25.3% | ₹4,184.26 | ₹4,379.47 | 65,537 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹4,873.70 | 2026-09-22 | ₹4,873.70 |
| cup low −22% ₹3,816.00 | 2026-10-26 | ₹3,816.00 |
| Pivot | 2026-11-30 | ₹4,440.90 |
| Last close | 2026-12-15 | ₹4,214.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 13.6% under the year's high ₹5,642.00 (2026-03-04) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 21.8% from ₹4,000.00 (2026-06-08) to ₹4,873.70 (2026-09-22) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.5%; the stock's usual weekly range 5.9%); ranges 6.5%, 4.1%, 6.0%, 8.7%, 6.2%, 2.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 64.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 1 such down week(s) (2026-12-04) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 21.7% from the left peak ₹4,873.70 (2026-09-22) to the low ₹3,816.00 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 21.7% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 21.7% against the Nifty 500's 6.6% over the same weeks: 3.3x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 3 of the cup's 8 weekly closes (37.5%) in its lower third (≤ ₹4,168.57) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.8 months, 2026-09-22 to 2026-12-15 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 12 sessions (2.4 weeks) from 2026-11-30 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹4,085.00 on 2026-12-07, -0.2% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 78.9% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹4,085.00 against the base's midpoint ₹4,344.85 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹4,085.00 against the 10-week average ₹4,162.42 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 8.0% from the pivot ₹4,440.90 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹4,440.90 is 8.9% below the left peak ₹4,873.70 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 21.7% down from the top, 1.1 months from the start (2026-09-22) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 11.6 weeks, 2026-09-22 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-12-04); 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 90 (first third = 100); -12.7% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 28.2% over 38 weeks (2026-03-13 → 2026-12-04) and has improved for 2 weeks since; still 27.5% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -5.7%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -3.5% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-03-04 | Right side of the W forming for 194 sessions; pivot ₹4,965.30 is 17.8% above the last close ₹4,214.50 | no | vs market, base length, second bottom, heavy selling, rs in base, rs recovery, rs outperform |
| Flat base | 2026-11-12 | Flat base forming for 23 sessions; pivot ₹4,440.90 is 5.4% above the last close ₹4,214.50 | no | clear uptrend, prior uptrend, flat length, rs recovery, rs outperform |
| Flat base | 2026-07-07 | Breakout on 2026-08-03 over the pivot ₹4,810.20 on volume +238.7% vs normal; last close ₹4,214.50, -12.4% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat length, consolidation, rs recovery, rs outperform |
| Base on top of base | 2026-01-05 | Breakout on 2026-02-09 over the pivot ₹5,450.00 on volume +37.2% vs normal; last close ₹4,214.50, -22.7% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | breakout volume |
| Ascending base | 2025-09-23 | Breakout on 2026-02-04 over the pivot ₹5,392.00 on volume +17.9% vs normal; last close ₹4,214.50, -21.8% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, three pullbacks, breakout volume, rs recovery |
| Cup with handle | 2025-08-22 | Breakout on 2025-12-19 over the pivot ₹4,890.50 on volume +62.1% vs normal; last close ₹4,214.50, -13.8% from the pivot — since fallen below the base's last low | no | vs market, handle length, upper half, rs recovery, rs outperform |
| Base on top of base | 2025-11-06 | Breakout on 2025-12-19 over the pivot ₹4,890.50 on volume +62.1% vs normal; last close ₹4,214.50, -13.8% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
