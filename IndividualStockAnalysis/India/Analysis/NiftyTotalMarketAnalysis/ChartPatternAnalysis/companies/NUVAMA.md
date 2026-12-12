# NUVAMA — Nuvama Wealth Management Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 18 sessions; pivot ₹1,964.30 is 12.2% above the last close ₹1,750.70.** Does not qualify — fails vs market, rounded, upper half, above 10wk.

![weekly chart with the general market](../charts/NUVAMA.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +20.4%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2023-09-26 (3.2 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.71x the average day of the 10 weeks before them — lighter — week by week 0.57x → 0.71x → 0.99x (rising), while the price went -3.8%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (419,493 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 238,469 | 0.57x | +0.8% |
| 2026-12-04 | 5 | 296,251 | 0.71x | -0.7% |
| 2026-12-08 (in progress) | 2 | 413,576 | 0.99x | -3.9% |
| **The 3 weeks** | 11 | 296,571 | **0.71x** | **-3.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,750.70 | ₹2,066.00 | ₹1,096.90 | 15.3% | ₹1,782.63 | ₹1,751.18 | 425,636 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹2,066.00 | 2026-07-24 | ₹2,066.00 |
| cup low −24% ₹1,578.60 | 2026-08-10 | ₹1,578.60 |
| Pivot | 2026-11-12 | ₹1,964.30 |
| Last close | 2026-12-08 | ₹1,750.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 88.3% from ₹1,096.90 (2026-03-23) to ₹2,066.00 (2026-07-24) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.2%; the stock's usual weekly range 7.0%); ranges 12.4%, 7.6%, 7.0%, 6.7%, 6.5%, 5.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-18) traded 46.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-09); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 23.6% from the left peak ₹2,066.00 (2026-07-24) to the low ₹1,578.60 (2026-08-10) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 23.6% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 23.6% against the Nifty 500's 0.5% over the same weeks: 49.8x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 6 weekly closes (33.3%) in its lower third (≤ ₹1,741.07) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.5 months, 2026-07-24 to 2026-12-08 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-12 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,736.50 on 2026-12-08, 5.1% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 47.9% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,736.50 against the base's midpoint ₹1,822.30 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,736.50 against the 10-week average ₹1,782.63 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 11.6% from the pivot ₹1,964.30 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,964.30 is 4.9% below the left peak ₹2,066.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 23.6% down from the top, 0.6 months from the start (2026-07-24) to the low (2026-08-10) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 18.8 weeks, 2026-07-24 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-08-07), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 101 then 101 (first third = 100); -16.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 19.8% over 2 weeks (2026-07-24 → 2026-08-07) and has improved for 18 weeks since; still 16.6% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +13.7%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -9.1% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-07-24 | Right side of the W forming for 94 sessions; pivot ₹1,964.30 is 12.2% above the last close ₹1,750.70 | no | vs market, second bottom, upper half, above 10wk |
| Double bottom | 2026-11-12 | Right side of the W forming for 18 sessions; pivot ₹1,913.70 is 9.3% above the last close ₹1,750.70 | no | depth, vs market, base length, consolidation, rs in base |
| Base on top of base | 2026-07-10 | Second base forming for 104 sessions; pivot ₹2,066.00 is 18.0% above the last close ₹1,750.70 | no | clear uptrend, short advance, rs in base |
| Base on top of base | 2026-11-17 | Second base forming for 15 sessions; pivot ₹1,919.00 is 9.6% above the last close ₹1,750.70 | no | second length, market new lows, consolidation, rs in base |
| Double bottom | 2026-09-02 | Breakout on 2026-11-17 over the pivot ₹1,886.50 on volume -5.2% vs normal; last close ₹1,750.70, -7.2% from the pivot | no | base length, breakout volume |
| Base on top of base | 2026-05-08 | Breakout on 2026-06-15 over the pivot ₹1,647.90 on volume +66.1% vs normal; last close ₹1,750.70, +6.2% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Double bottom | 2025-06-30 | Breakout on 2026-05-08 over the pivot ₹1,531.00 on volume +1387.6% vs normal; last close ₹1,750.70, +14.4% from the pivot | no | vs market, base length, rs recovery |
| Double bottom | 2025-12-26 | Breakout on 2026-05-07 over the pivot ₹1,406.30 on volume +155.0% vs normal; last close ₹1,750.70, +24.5% from the pivot | no | clear uptrend, vs market, second bottom, rs recovery, rs outperform |
| Flat base | 2025-11-10 | Breakout on 2025-12-24 over the pivot ₹1,519.70 on volume +303.8% vs normal; last close ₹1,750.70, +15.2% from the pivot | no | clear uptrend, rs in base, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
