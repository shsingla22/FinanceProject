# DOLPHIN — DOLPHIN OFF ENT (IND) L

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 19 sessions; pivot ₹694.90 is 13.2% above the last close ₹614.05.** Does not qualify — fails vs market, rounded, base length, upper half, above 10wk, handle drop, rs in base, rs recovery.

![weekly chart with the general market](../charts/DOLPHIN.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,055). It ranks 1,055 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +74.8%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2023-08-21 (3.3 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.56x the average day of the 10 weeks before them — lighter — week by week 0.26x → 0.72x → 0.79x (rising), while the price went -1.9%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (37,510 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 9,601 | 0.26x | -3.1% |
| 2026-12-04 | 5 | 26,990 | 0.72x | +6.3% |
| 2026-12-08 (in progress) | 2 | 29,596 | 0.79x | -4.8% |
| **The 3 weeks** | 11 | 21,140 | **0.56x** | **-1.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹614.05 | ₹749.50 | ₹322.00 | 18.1% | ₹625.93 | ₹533.64 | 26,877 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹749.50 | 2026-09-23 | ₹749.50 |
| cup low −27% ₹547.95 | 2026-10-23 | ₹547.95 |
| Pivot | 2026-11-11 | ₹694.90 |
| Last close | 2026-12-08 | ₹614.05 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 132.8% from ₹322.00 (2025-12-10) to ₹749.50 (2026-09-23) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 6.4%; the stock's usual weekly range 10.7%); ranges 14.4%, 7.6%, 7.5%, 8.4%, 12.4%, 7.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 50.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 26.9% from the left peak ₹749.50 (2026-09-23) to the low ₹547.95 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 26.9% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 26.9% against the Nifty 500's 6.6% over the same weeks: 4.1x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 7 weekly closes (28.6%) in its lower third (≤ ₹615.13) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.5 months, 2026-09-23 to 2026-12-08 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 19 sessions (3.8 weeks) from 2026-11-11 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹594.10 on 2026-11-26, 7.9% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 12.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹594.10 against the base's midpoint ₹648.73 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹594.10 against the 10-week average ₹631.77 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 14.5% from the pivot ₹694.90 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹694.90 is 7.3% below the left peak ₹749.50 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 26.9% down from the top, 1.0 months from the start (2026-09-23) to the low (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 10.4 weeks, 2026-09-23 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 93 then 88 (first third = 100); -16.9% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 16.9% over 11 weeks (2026-09-25 → 2026-12-08) and has improved for 0 weeks since; still 16.9% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +56.8%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -9.1% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-11-11 | Handle forming for 5 sessions; pivot ₹687.90 is 12.0% above the last close ₹614.05 | no | vs market, rounded, base length, upper half, above 10wk, consolidation, rs in base, rs recovery |
| Double bottom | 2026-11-11 | Right side of the W forming for 19 sessions; pivot ₹687.90 is 12.0% above the last close ₹614.05 | no | vs market, base length, consolidation, rs in base, rs recovery |
| Flat base | 2026-11-11 | Flat base forming for 19 sessions; pivot ₹694.90 is 13.2% above the last close ₹614.05 | no | flat length, consolidation, rs in base, rs recovery |
| Double bottom | 2026-03-09 | Breakout on 2026-08-12 over the pivot ₹445.00 on volume +3816.7% vs normal; last close ₹614.05, +38.0% from the pivot | no | vs market, rs in base, rs recovery |
| Flat base | 2026-04-07 | Breakout on 2026-08-12 over the pivot ₹446.45 on volume +3816.7% vs normal; last close ₹614.05, +37.5% from the pivot | no | clear uptrend, flat depth, rs recovery |
| Double bottom | 2026-01-16 | Breakout on 2026-03-09 over the pivot ₹474.00 on volume +153.9% vs normal; last close ₹614.05, +29.5% from the pivot | no | clear uptrend, vs market, base length, upper half, above 10wk, no wedge, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
