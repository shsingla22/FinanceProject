# SCHAEFFLER — Schaeffler India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 6 sessions; pivot ₹3,946.80 is 7.0% above the last close ₹3,687.20.** Does not qualify — fails prior uptrend, vs market, base length, upper half, above 10wk, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/SCHAEFFLER.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -5.2%, Nifty 500 +2.0%, Nifty Midcap 150 +2.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2000-11-29 (26.0 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 2.89x the average day of the 10 weeks before them — heavier — week by week 2.61x → 3.85x → 1.07x (mixed), while the price went +2.3%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (91,291 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 238,094 | 2.61x | +1.6% |
| 2026-12-04 | 5 | 351,058 | 3.85x | +0.0% |
| 2026-12-08 (in progress) | 2 | 97,465 | 1.07x | +0.8% |
| **The 3 weeks** | 11 | 263,872 | **2.89x** | **+2.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,687.20 | ₹4,467.70 | ₹3,420.00 | 17.5% | ₹3,618.82 | ₹3,923.17 | 130,966 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹4,260.00 | 2026-09-18 | ₹4,260.00 |
| cup low −20% ₹3,420.00 | 2026-10-26 | ₹3,420.00 |
| Pivot | 2026-12-01 | ₹3,946.80 |
| Last close | 2026-12-08 | ₹3,687.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 4.6% under the year's high ₹4,467.70 (2026-03-06); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 21.1% from ₹3,518.40 (2026-01-22) to ₹4,260.00 (2026-09-18) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 3.3%; the stock's usual weekly range 5.5%); ranges 9.7%, 3.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-09) traded 43.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-27, 2026-12-04); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 19.7% from the left peak ₹4,260.00 (2026-09-18) to the low ₹3,420.00 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 19.7% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 19.7% against the Nifty 500's 6.6% over the same weeks: 3.0x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 9 of the cup's 12 weekly closes (75.0%) in its lower third (≤ ₹3,700.00) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.7 months, 2026-09-18 to 2026-12-08 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 6 sessions (1.2 weeks) from 2026-12-01 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹3,617.80 on 2026-12-07, 0.9% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 93.7% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹3,617.80 against the base's midpoint ₹3,840.00 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹3,617.80 against the 10-week average ₹3,618.42 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 8.3% from the pivot ₹3,946.80 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹3,946.80 is 7.4% below the left peak ₹4,260.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 19.7% down from the top, 1.2 months from the start (2026-09-18) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 11.0 weeks, 2026-09-18 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 3 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-09), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 90 then 87 (first third = 100); -17.8% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 23.8% over 35 weeks (2026-03-20 → 2026-11-20) and has improved for 3 weeks since; still 22.7% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -8.0%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -7.0% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-09-18 | Flat base forming for 55 sessions; pivot ₹4,260.00 is 15.5% above the last close ₹3,687.20 | no | prior uptrend, flat depth, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-06-22 | Breakout on 2026-09-18 over the pivot ₹4,213.20 on volume +152.5% vs normal; last close ₹3,687.20, -12.5% from the pivot — since fallen below the base's last low | no | prior uptrend, depth, vs market, handle length, upper half, above 10wk, rs outperform |
| Double bottom | 2026-04-27 | Breakout on 2026-06-19 over the pivot ₹4,297.00 on volume +192.0% vs normal; last close ₹3,687.20, -14.2% from the pivot | no | vs market, base length, rs in base |
| Double bottom | 2026-03-06 | Breakout on 2026-04-22 over the pivot ₹4,240.00 on volume +9.2% vs normal; last close ₹3,687.20, -13.0% from the pivot | no | clear uptrend, base length, breakout volume, consolidation, rs in base |
| Cup with handle | 2025-11-03 | Breakout on 2026-02-24 over the pivot ₹4,071.30 on volume +435.5% vs normal; last close ₹3,687.20, -9.4% from the pivot — since fallen below the base's last low | no | vs market, rounded, upper half, above 10wk, no wedge, rs outperform |
| Double bottom | 2025-11-03 | Breakout on 2026-02-24 over the pivot ₹4,071.30 on volume +435.5% vs normal; last close ₹3,687.20, -9.4% from the pivot — since fallen below the base's last low | no | vs market, second bottom, upper half, above 10wk, no wedge, rs outperform |
| Base on top of base | 2026-02-09 | Breakout on 2026-02-24 over the pivot ₹4,071.30 on volume +435.5% vs normal; last close ₹3,687.20, -9.4% from the pivot — since fallen below the base's last low | no | clear uptrend, second length, market new lows, consolidation, rs outperform |
| Flat base | 2026-01-09 | Breakout on 2026-02-09 over the pivot ₹3,937.60 on volume +0.4% vs normal; last close ₹3,687.20, -6.4% from the pivot | no | clear uptrend, flat length, breakout volume, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
