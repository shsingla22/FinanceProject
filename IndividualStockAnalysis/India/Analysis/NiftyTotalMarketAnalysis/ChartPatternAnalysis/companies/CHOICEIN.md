# CHOICEIN — Choice International Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 8 sessions; pivot ₹785.00 is 2.0% above the last close ₹769.40.** Does not qualify — fails vs market, rounded, base length, rs recovery.

![weekly chart with the general market](../charts/CHOICEIN.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +0.4%, Nifty 500 +1.6%, Nifty Smallcap 250 +9.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2022-04-08 (4.7 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"). It made its 52-week low ₹568.70 on 2026-03-23, with the Nifty 500 in a correction, and is +35.3% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.55x the average day of the 10 weeks before them — heavier — week by week 1.45x → 1.75x → 1.42x (mixed), while the price went +5.7%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (525,846 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 765,072 | 1.45x | +5.8% |
| 2026-12-04 | 5 | 918,760 | 1.75x | +0.2% |
| 2026-12-11 | 5 | 744,288 | 1.42x | -0.3% |
| **The 3 weeks** | 14 | 812,538 | **1.55x** | **+5.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹769.40 | ₹860.50 | ₹568.70 | 10.6% | ₹738.08 | ₹752.55 | 625,111 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹799.00 | 2026-09-28 | ₹799.00 |
| cup low −16% ₹671.70 | 2026-10-26 | ₹671.70 |
| Pivot | 2026-12-02 | ₹785.00 |
| Last close | 2026-12-11 | ₹769.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 7.1% under the year's high ₹860.50 (2026-01-05); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 40.5% from ₹568.70 (2026-03-23) to ₹799.00 (2026-09-28) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 3.7%; the stock's usual weekly range 6.2%); ranges 5.7%, 4.7%, 4.8%, 6.7%, 2.7%, 2.5% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 81.1% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30, 2026-11-08, 2026-12-04); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 15.9% from the left peak ₹799.00 (2026-09-28) to the low ₹671.70 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 15.9% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 15.9% against the Nifty 500's 3.8% over the same weeks: 4.2x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 5 weekly closes (40.0%) in its lower third (≤ ₹714.13) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.4 months, 2026-09-28 to 2026-12-11 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 8 sessions (1.6 weeks) from 2026-12-02 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹759.00 on 2026-12-11, 0.7% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 116.8% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹759.00 against the base's midpoint ₹735.35 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹759.00 against the 10-week average ₹738.08 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 3.3% from the pivot ₹785.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹785.00 is 1.8% below the left peak ₹799.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 15.9% down from the top, 0.9 months from the start (2026-09-28) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 10.4 weeks, 2026-09-28 to 2026-12-11 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | a head-and-shoulders bottom: shoulders 2026-10-01 ₹706.75 and 2026-11-19 ₹709.50, head 2026-10-26 ₹671.70 | ❌ **fail** |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 98 (first third = 100); -3.5% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 15.5% over 19 weeks (2026-07-10 → 2026-11-20) and has improved for 3 weeks since; still 11.2% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock +17.3%, the Nifty 500 +9.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -3.6% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-11 | Right side of the W forming for 85 sessions; pivot ₹785.00 is 2.0% above the last close ₹769.40 | no | clear uptrend, upper half, rs in base, rs recovery |
| Base on top of base | 2026-07-09 | Second base forming for 108 sessions; pivot ₹854.30 is 11.0% above the last close ₹769.40 | no | clear uptrend, short advance, rs in base, rs recovery |
| Base on top of base | 2026-11-27 | Second base forming for 11 sessions; pivot ₹785.00 is 2.0% above the last close ₹769.40 | no | clear uptrend, second length, market new lows, consolidation, rs in base, rs recovery |
| Base on top of base | 2026-11-02 | Breakout on 2026-11-27 over the pivot ₹765.90 on volume +187.8% vs normal; last close ₹769.40, +0.5% from the pivot (the same base also meets the flat base rules) | no | second length, market new lows, consolidation, rs recovery |
| Double bottom | 2026-09-28 | Breakout on 2026-11-02 over the pivot ₹746.70 on volume +185.8% vs normal; last close ₹769.40, +3.0% from the pivot | no | vs market, base length, second bottom, consolidation |
| Flat base | 2026-04-21 | Breakout on 2026-06-29 over the pivot ₹739.95 on volume +234.2% vs normal; last close ₹769.40, +4.0% from the pivot | no | clear uptrend, rs recovery, rs outperform |
| Double bottom | 2026-04-21 | Breakout on 2026-06-15 over the pivot ₹696.00 on volume +101.1% vs normal; last close ₹769.40, +10.5% from the pivot | no | clear uptrend, depth, vs market, base length, upper half, above 10wk, rs in base, rs recovery, rs outperform |
| Base on top of base | 2025-08-19 | Breakout on 2026-01-02 over the pivot ₹846.00 on volume +1.2% vs normal; last close ₹769.40, -9.1% from the pivot (the same base also meets the flat base rules) | no | on top, market new lows, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
