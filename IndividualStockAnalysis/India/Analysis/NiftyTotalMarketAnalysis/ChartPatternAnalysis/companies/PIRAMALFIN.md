# PIRAMALFIN — Piramal Finance Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 22 sessions; pivot ₹2,201.00 is 17.4% above the last close ₹1,874.90.** Does not qualify — fails vs market, rounded, upper half, above 10wk, handle drop, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/PIRAMALFIN.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +23.6%, Nifty 500 +2.0%, Nifty Midcap 150 +2.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2025-11-07 (1.1 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.71x the average day of the 10 weeks before them — lighter — week by week 0.42x → 1.00x → 0.55x (mixed), while the price went -7.1%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (414,482 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 173,523 | 0.42x | -4.0% |
| 2026-12-04 | 5 | 415,978 | 1.00x | -5.0% |
| 2026-12-08 (in progress) | 2 | 227,482 | 0.55x | +1.8% |
| **The 3 weeks** | 11 | 293,541 | **0.71x** | **-7.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,874.90 | ₹2,326.40 | ₹1,416.50 | 19.4% | ₹1,957.28 | ₹2,063.37 | 374,406 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹2,326.40 | 2026-09-09 | ₹2,326.40 |
| cup low −23% ₹1,781.20 | 2026-09-24 | ₹1,781.20 |
| Pivot | 2026-11-06 | ₹2,201.00 |
| Last close | 2026-12-08 | ₹1,874.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 84.6% from ₹1,260.00 (2025-11-07) to ₹2,326.40 (2026-09-09) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.5%; the stock's usual weekly range 7.5%); ranges 17.5%, 5.2%, 6.5%, 7.0%, 8.7%, 3.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 65.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 23.4% from the left peak ₹2,326.40 (2026-09-09) to the low ₹1,781.20 (2026-09-24) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 23.4% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 23.4% against the Nifty 500's 2.1% over the same weeks: 11.2x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 0 of the cup's 3 weekly closes (0.0%) in its lower third (≤ ₹1,962.93) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 3.0 months, 2026-09-09 to 2026-12-08 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 22 sessions (4.4 weeks) from 2026-11-06 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,811.30 on 2026-12-02, 11.6% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 6.0% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,811.30 against the base's midpoint ₹2,053.80 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,811.30 against the 10-week average ₹1,972.75 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 17.7% from the pivot ₹2,201.00 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹2,201.00 is 5.4% below the left peak ₹2,326.40 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 23.4% down from the top, 0.5 months from the start (2026-09-09) to the low (2026-09-24) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 12.2 weeks, 2026-09-09 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-09-25), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 92 then 83 (first third = 100); -21.7% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 24.0% over 11 weeks (2026-09-18 → 2026-12-04) and has improved for 1 weeks since; still 23.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -4.6%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -7.0% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-09 | Right side of the W forming for 61 sessions; pivot ₹2,201.00 is 17.4% above the last close ₹1,874.90 | no | vs market, second bottom, rs in base, rs recovery, rs outperform |
| Flat base | 2026-11-06 | Flat base forming for 22 sessions; pivot ₹2,201.00 is 17.4% above the last close ₹1,874.90 | no | flat length, flat depth, sideways, consolidation, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-07-01 | Breakout on 2026-08-26 over the pivot ₹2,220.00 on volume +122.3% vs normal; last close ₹1,874.90, -15.5% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | market new lows |
| Cup with handle | 2026-07-01 | Breakout on 2026-08-21 over the pivot ₹2,158.40 on volume +15.1% vs normal; last close ₹1,874.90, -13.1% from the pivot — since fallen below the base's last low | no | depth, vs market, rounded, base length, shakeout, upper half, above 10wk, breakout volume, rs in base |
| Double bottom | 2026-04-28 | Breakout on 2026-06-19 over the pivot ₹2,031.00 on volume +265.3% vs normal; last close ₹1,874.90, -7.7% from the pivot | no | depth, vs market, base length, three bottoms |
| Base on top of base | 2026-04-28 | Breakout on 2026-06-19 over the pivot ₹2,091.00 on volume +265.3% vs normal; last close ₹1,874.90, -10.3% from the pivot (the same base also meets the flat base rules) | no | market new lows, three bottoms |
| Ascending base | 2026-03-27 | Breakout on 2026-06-19 over the pivot ₹2,073.20 on volume +265.3% vs normal; last close ₹1,874.90, -9.6% from the pivot | no | three pullbacks, higher lows, market pullbacks |
| Base on top of base | 2026-03-20 | Breakout on 2026-04-28 over the pivot ₹1,949.00 on volume +3035.6% vs normal; last close ₹1,874.90, -3.8% from the pivot (another base of the same kind, from 2026-01-07, broke out the same day) | no | on top, rs recovery |
| Double bottom | 2026-01-19 | Breakout on 2026-03-20 over the pivot ₹1,828.50 on volume +80.0% vs normal; last close ₹1,874.90, +2.5% from the pivot | no | vs market, base length |
| Cup with handle | 2025-11-21 | Breakout on 2026-01-02 over the pivot ₹1,707.50; last close ₹1,874.90, +9.8% from the pivot | no | vs market, rounded, base length, shakeout, upper half, no wedge, consolidation |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
