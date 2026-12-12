# AARTIIND — Aarti Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 7 sessions; pivot ₹465.90 is 5.1% above the last close ₹443.50.** Does not qualify — fails clear uptrend, vs market, base length, shakeout, upper half, above 10wk, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/AARTIIND.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +22.2%, Nifty 500 +1.6%, Nifty Smallcap 250 +9.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-02-08 (31.8 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.78x the average day of the 10 weeks before them — about the same — week by week 0.75x → 0.93x → 0.66x (mixed), while the price went -1.3%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (748,638 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 562,819 | 0.75x | -2.5% |
| 2026-12-04 | 5 | 693,512 | 0.93x | +2.5% |
| 2026-12-11 | 5 | 494,859 | 0.66x | -1.2% |
| **The 3 weeks** | 14 | 585,224 | **0.78x** | **-1.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹443.50 | ₹551.75 | ₹338.05 | 19.6% | ₹453.54 | ₹476.75 | 759,292 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹492.80 | 2026-11-13 | ₹492.80 |
| cup low −12% ₹433.30 | 2026-11-25 | ₹433.30 |
| Pivot | 2026-12-03 | ₹465.90 |
| Last close | 2026-12-11 | ₹443.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 10.7% under the year's high ₹551.75 (2026-08-25) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 45.8% from ₹338.05 (2026-01-21) to ₹492.80 (2026-11-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 4.2%; the stock's usual weekly range 7.1%); ranges 7.0%, 4.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-20) traded 64.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 12.1% from the left peak ₹492.80 (2026-11-13) to the low ₹433.30 (2026-11-25) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 12.1% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 12.1% against the Nifty 500's 1.4% over the same weeks: 8.5x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 3 of the cup's 4 weekly closes (75.0%) in its lower third (≤ ₹453.13) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 0.9 months, 2026-11-13 to 2026-12-11 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 7 sessions (1.4 weeks) from 2026-12-03 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹443.00 on 2026-12-11, 0.1% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 53.5% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹443.00 against the base's midpoint ₹463.05 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹443.00 against the 10-week average ₹453.54 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 4.9% from the pivot ₹465.90 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹465.90 is 5.5% below the left peak ₹492.80 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 12.1% down from the top, 0.4 months from the start (2026-11-13) to the low (2026-11-25) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.0 weeks, 2026-11-13 to 2026-12-11 — a square box (4–7 weeks, 12.1% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-13), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 94 (first third = 100); -9.9% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 20.3% over 13 weeks (2026-08-28 → 2026-11-27) and has improved for 2 weeks since; still 20.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock +3.7%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -8.0% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-13 | Right side of the W forming for 20 sessions; pivot ₹465.90 is 5.1% above the last close ₹443.50 | no | clear uptrend, vs market, base length, second bottom, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-11-11 | Second base forming for 22 sessions; pivot ₹492.80 is 11.1% above the last close ₹443.50 (the same base also meets the flat base rules) | no | market new lows, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-10-16 | Breakout on 2026-11-11 over the pivot ₹464.50 on volume +185.5% vs normal; last close ₹443.50, -4.5% from the pivot | no | vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, consolidation, rs recovery, rs outperform |
| Base on top of base | 2026-05-04 | Breakout on 2026-08-12 over the pivot ₹523.10 on volume +291.0% vs normal; last close ₹443.50, -15.2% from the pivot (the same base also meets the flat base rules) (another base of the same kind, from 2026-07-16, broke out the same day) | no | clear uptrend, market new lows |
| Ascending base | 2026-05-27 | Breakout on 2026-08-12 over the pivot ₹510.90 on volume +291.0% vs normal; last close ₹443.50, -13.2% from the pivot — since fallen below the base's last low | no | three pullbacks, market pullbacks |
| Double bottom | 2026-05-04 | Breakout on 2026-07-16 over the pivot ₹501.40 on volume -17.7% vs normal; last close ₹443.50, -11.5% from the pivot | no | vs market, base length, breakout volume |
| Base on top of base | 2026-02-09 | Breakout on 2026-04-27 over the pivot ₹480.20 on volume +156.5% vs normal; last close ₹443.50, -7.6% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, short advance |
| Double bottom | 2026-02-10 | Breakout on 2026-04-22 over the pivot ₹456.75 on volume +46.7% vs normal; last close ₹443.50, -2.9% from the pivot | no | clear uptrend, base length, rs recovery |
| Double bottom | 2025-11-07 | Breakout on 2026-02-03 over the pivot ₹392.70 on volume +1909.7% vs normal; last close ₹443.50, +12.9% from the pivot | no | clear uptrend, prior uptrend, vs market, rs recovery, rs outperform |
| Flat base | 2025-09-12 | Breakout on 2026-02-03 over the pivot ₹419.50 on volume +1909.7% vs normal; last close ₹443.50, +5.7% from the pivot | no | clear uptrend, prior uptrend, flat depth, rs in base, rs recovery, rs outperform |
| Base on top of base | 2025-12-23 | Breakout on 2026-02-03 over the pivot ₹392.70 on volume +1909.7% vs normal; last close ₹443.50, +12.9% from the pivot | no | clear uptrend, prior uptrend, on top, rs recovery, rs outperform |
| Cup with handle | 2025-11-07 | Breakout on 2025-12-23 over the pivot ₹382.80 on volume +78.7% vs normal; last close ₹443.50, +15.9% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, shakeout, upper half, above 10wk, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
