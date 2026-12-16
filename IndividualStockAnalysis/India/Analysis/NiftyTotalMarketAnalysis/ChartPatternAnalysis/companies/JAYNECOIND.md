# JAYNECOIND — Jayaswal Neco Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 41 sessions; pivot ₹103.90 is 9.5% above the last close ₹94.86.** Does not qualify — fails clear uptrend, vs market, handle length, upper half, above 10wk, no wedge, handle drop, rs outperform.

![weekly chart with the general market](../charts/JAYNECOIND.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +35.8%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-05-10 (31.6 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.84x the average day of the 10 weeks before them — about the same — week by week 0.81x → 0.89x → 0.76x (mixed), while the price went +6.2%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (3,360,270 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 2,731,815 | 0.81x | +5.8% |
| 2026-12-11 | 5 | 2,990,786 | 0.89x | +1.1% |
| 2026-12-15 (in progress) | 2 | 2,538,624 | 0.76x | -0.8% |
| **The 3 weeks** | 12 | 2,807,521 | **0.84x** | **+6.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹94.86 | ₹117.00 | ₹66.40 | 18.9% | ₹92.21 | ₹91.75 | 3,265,896 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹105.17 | 2026-08-25 | ₹105.17 |
| cup low −19% ₹85.22 | 2026-09-04 | ₹85.22 |
| Pivot | 2026-10-16 | ₹103.90 |
| Last close | 2026-12-15 | ₹94.86 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 10.1% under the year's high ₹117.00 (2026-05-08) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 84.1% from ₹57.12 (2025-09-01) to ₹105.17 (2026-08-25) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 4 tight week(s) of the last 6 (range ≤ 5.8%; the stock's usual weekly range 9.6%); ranges 3.9%, 5.3%, 6.7%, 7.7%, 5.4%, 4.3% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-18) traded 33.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-16); 1 such down week(s) (2026-09-04) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 19.0% from the left peak ₹105.17 (2026-08-25) to the low ₹85.22 (2026-09-04) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 19.0% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 19.0% against the Nifty 500's 1.6% over the same weeks: 11.5x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 5 of the cup's 6 weekly closes (83.3%) in its lower third (≤ ₹91.87) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 3.7 months, 2026-08-25 to 2026-12-15 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 41 sessions (8.2 weeks) from 2026-10-16 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹86.21 on 2026-10-23, 6.0% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 28.6% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹86.21 against the base's midpoint ₹95.19 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹86.21 against the 10-week average ₹92.78 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 17.0% from the pivot ₹103.90 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹103.90 is 1.2% below the left peak ₹105.17 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 19.0% down from the top, 0.3 months from the start (2026-08-25) to the low (2026-09-04) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 15.4 weeks, 2026-08-25 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-09-04); 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-09-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 102 then 96 (first third = 100); -6.9% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 26.1% over 12 weeks (2026-05-08 → 2026-07-31) and has improved for 20 weeks since; still 21.0% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +1.0%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +0.6% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-10-16 | Handle forming for 5 sessions; pivot ₹99.84 is 5.2% above the last close ₹94.86 | no | clear uptrend, vs market, base length, upper half, rs outperform |
| Double bottom | 2026-08-25 | Right side of the W forming for 77 sessions; pivot ₹103.90 is 9.5% above the last close ₹94.86 | no | clear uptrend, vs market, second bottom, rs outperform |
| Base on top of base | 2026-08-24 | Second base forming for 78 sessions; pivot ₹105.17 is 10.9% above the last close ₹94.86 (the same base also meets the flat base rules) | no | clear uptrend, on top, rs outperform |
| Flat base | 2026-07-13 | Breakout on 2026-08-21 over the pivot ₹95.99 on volume +279.3% vs normal; last close ₹94.86, -1.2% from the pivot | no | clear uptrend, rs recovery |
| Double bottom | 2026-01-05 | Breakout on 2026-04-13 over the pivot ₹84.17 on volume +287.9% vs normal; last close ₹94.86, +12.7% from the pivot | no | vs market |
| Flat base | 2026-02-19 | Breakout on 2026-04-13 over the pivot ₹84.17 on volume +287.9% vs normal; last close ₹94.86, +12.7% from the pivot | no | clear uptrend, flat depth |
| Double bottom | 2026-02-19 | Breakout on 2026-04-02 over the pivot ₹77.16 on volume +48.5% vs normal; last close ₹94.86, +22.9% from the pivot | no | clear uptrend, base length, consolidation |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
