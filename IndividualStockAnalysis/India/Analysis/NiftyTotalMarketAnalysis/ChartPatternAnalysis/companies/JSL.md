# JSL — Jindal Stainless Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 7 sessions; pivot ₹743.50 is 4.4% above the last close ₹712.25.** Does not qualify — fails clear uptrend, prior uptrend, rounded, upper half, above 10wk, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/JSL.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -6.4%, Nifty 500 +2.0%, Nifty Midcap 150 +2.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2003-11-17 (23.1 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.59x the average day of the 10 weeks before them — lighter — week by week 0.54x → 0.70x → 0.41x (mixed), while the price went -3.3%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (709,276 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 380,168 | 0.54x | -2.4% |
| 2026-12-04 | 5 | 495,109 | 0.70x | -1.3% |
| 2026-12-08 (in progress) | 2 | 289,689 | 0.41x | +0.4% |
| **The 3 weeks** | 11 | 415,963 | **0.59x** | **-3.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹712.25 | ₹884.00 | ₹652.25 | 19.4% | ₹710.16 | ₹716.88 | 562,683 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹794.00 | 2026-09-09 | ₹794.00 |
| cup low −16% ₹665.75 | 2026-11-06 | ₹665.75 |
| Pivot | 2026-11-30 | ₹743.50 |
| Last close | 2026-12-08 | ₹712.25 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 10.2% under the year's high ₹884.00 (2026-01-07) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 21.7% from ₹652.25 (2026-06-11) to ₹794.00 (2026-09-09) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 3.7%; the stock's usual weekly range 6.1%); ranges 4.2%, 5.8%, 5.7%, 2.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 49.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 16.2% from the left peak ₹794.00 (2026-09-09) to the low ₹665.75 (2026-11-06) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 16.2% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 16.2% against the Nifty 500's 6.7% over the same weeks: 2.4x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 3 of the cup's 11 weekly closes (27.3%) in its lower third (≤ ₹708.50) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 3.0 months, 2026-09-09 to 2026-12-08 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 7 sessions (1.4 weeks) from 2026-11-30 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹698.20 on 2026-12-07, 1.1% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 30.3% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹698.20 against the base's midpoint ₹729.88 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹698.20 against the 10-week average ₹709.83 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 6.1% from the pivot ₹743.50 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹743.50 is 6.4% below the left peak ₹794.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 16.2% down from the top, 1.9 months from the start (2026-09-09) to the low (2026-11-06) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 12.2 weeks, 2026-09-09 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 90 (first third = 100); -11.3% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 17.4% over 49 weeks (2026-01-02 → 2026-12-08) and has improved for 0 weeks since; still 17.4% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +7.0%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -4.7% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-04-21 | Right side of the W forming for 159 sessions; pivot ₹794.00 is 11.5% above the last close ₹712.25 | no | vs market, base length, second bottom, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-09-09 | Right side of the W forming for 61 sessions; pivot ₹747.25 is 4.9% above the last close ₹712.25 | no | clear uptrend, prior uptrend, depth, handle length, upper half, above 10wk, no wedge, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-07-16 | Breakout on 2026-09-09 over the pivot ₹756.00 on volume +1176.1% vs normal; last close ₹712.25, -5.8% from the pivot | no | market new lows, rs recovery, rs outperform |
| Cup with handle | 2026-04-21 | Breakout on 2026-07-16 over the pivot ₹732.40 on volume +11.1% vs normal; last close ₹712.25, -2.8% from the pivot | no | vs market, upper half, above 10wk, no wedge, breakout volume, rs recovery, rs outperform |
| Base on top of base | 2025-08-25 | Breakout on 2025-12-30 over the pivot ₹826.00 on volume +407.7% vs normal; last close ₹712.25, -13.8% from the pivot — since fallen below the base's last low (the same base also meets the base on top of base and base on top of base and flat base rules) | no | clear uptrend, market new lows, three bottoms |
| Cup with handle | 2025-10-29 | Breakout on 2025-12-10 over the pivot ₹776.40 on volume -10.4% vs normal; last close ₹712.25, -8.3% from the pivot — since fallen below the base's last low | no | vs market, rounded, base length, shakeout, upper half, above 10wk, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
