# SKIPPER — Skipper Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 7 sessions; pivot ₹537.50 is 6.4% above the last close ₹505.25.** Does not qualify — fails clear uptrend, vs market, rounded, base length, upper half, above 10wk, rs recovery, rs outperform.

![weekly chart with the general market](../charts/SKIPPER.png)

**The market around it.** It ranks 754 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +11.9%, Nifty 500 +1.6%, Nifty Microcap 250 +11.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2015-05-27 (11.5 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.76x the average day of the 10 weeks before them — about the same — week by week 0.89x → 1.02x → 0.38x (mixed), while the price went +3.3%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (628,848 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 559,586 | 0.89x | +4.3% |
| 2026-12-04 | 5 | 642,409 | 1.02x | +2.3% |
| 2026-12-11 | 5 | 241,416 | 0.38x | -3.2% |
| **The 3 weeks** | 14 | 475,533 | **0.76x** | **+3.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹505.25 | ₹616.80 | ₹327.05 | 18.1% | ₹507.75 | ₹530.86 | 547,921 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹546.75 | 2026-11-05 | ₹546.75 |
| cup low −13% ₹473.65 | 2026-11-25 | ₹473.65 |
| Pivot | 2026-12-03 | ₹537.50 |
| Last close | 2026-12-11 | ₹505.25 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 11.4% under the year's high ₹616.80 (2026-09-07) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 67.2% from ₹327.05 (2026-03-09) to ₹546.75 (2026-11-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 5.0%; the stock's usual weekly range 8.4%); ranges 7.9%, 7.8%, 4.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 83.6% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 13.4% from the left peak ₹546.75 (2026-11-05) to the low ₹473.65 (2026-11-25) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 13.4% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 13.4% against the Nifty 500's 1.4% over the same weeks: 9.5x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 1 of the cup's 4 weekly closes (25.0%) in its lower third (≤ ₹498.02) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.2 months, 2026-11-05 to 2026-12-11 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 7 sessions (1.4 weeks) from 2026-12-03 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹502.05 on 2026-12-11, 2.2% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 41.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹502.05 against the base's midpoint ₹510.20 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹502.05 against the 10-week average ₹507.75 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 6.6% from the pivot ₹537.50 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹537.50 is 1.7% below the left peak ₹546.75 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 13.4% down from the top, 0.7 months from the start (2026-11-05) to the low (2026-11-25) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 5.2 weeks, 2026-11-05 to 2026-12-11 — a square box (4–7 weeks, 13.4% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-08), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 98 (first third = 100); -5.4% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 20.1% over 11 weeks (2026-09-04 → 2026-11-20) and has improved for 3 weeks since; still 18.0% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock -3.0%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -7.3% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-07 | Right side of the W forming for 66 sessions; pivot ₹580.00 is 14.8% above the last close ₹505.25 | no | vs market, rs in base, rs recovery, rs outperform |
| Flat base | 2026-11-05 | Flat base forming for 26 sessions; pivot ₹546.75 is 8.2% above the last close ₹505.25 | no | clear uptrend, rs recovery, rs outperform |
| Double bottom | 2026-07-06 | Breakout on 2026-08-24 over the pivot ₹574.50 on volume +315.8% vs normal; last close ₹505.25, -12.1% from the pivot | no | vs market, base length, second bottom |
| Double bottom | 2026-06-04 | Breakout on 2026-07-03 over the pivot ₹569.50 on volume -30.8% vs normal; last close ₹505.25, -11.3% from the pivot | no | clear uptrend, depth, vs market, base length, breakout volume |
| Base on top of base | 2026-04-21 | Breakout on 2026-05-29 over the pivot ₹529.70 on volume +331.0% vs normal; last close ₹505.25, -4.6% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows, rs recovery |
| Double bottom | 2026-01-02 | Breakout on 2026-04-17 over the pivot ₹410.00 on volume +193.3% vs normal; last close ₹505.25, +23.2% from the pivot | no | clear uptrend, vs market, rs recovery, rs outperform |
| Double bottom | 2026-02-10 | Breakout on 2026-04-08 over the pivot ₹369.70 on volume +2.3% vs normal; last close ₹505.25, +36.7% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
