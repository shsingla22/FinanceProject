# JUBLCPL — JUBILANT AGRI N CON PRO L

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 5 sessions; pivot ₹1,938.00 is 9.0% above the last close ₹1,777.50.** Does not qualify — fails clear uptrend, vs market, base length, upper half, above 10wk, consolidation, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/JUBLCPL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 981). It ranks 981 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -25.0%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2025-02-14 (1.8 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.74x the average day of the 10 weeks before them — lighter — week by week 0.62x → 1.00x → 0.35x (mixed), while the price went -0.8%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (7,253 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 4,495 | 0.62x | -1.7% |
| 2026-12-04 | 5 | 7,257 | 1.00x | +1.0% |
| 2026-12-08 (in progress) | 2 | 2,530 | 0.35x | -0.2% |
| **The 3 weeks** | 11 | 5,393 | **0.74x** | **-0.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,777.50 | ₹2,550.00 | ₹1,460.00 | 30.3% | ₹1,826.66 | ₹1,953.40 | 6,239 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹2,026.00 | 2026-11-02 | ₹2,026.00 |
| cup low −15% ₹1,716.30 | 2026-11-25 | ₹1,716.30 |
| Pivot | 2026-12-02 | ₹1,938.00 |
| Last close | 2026-12-08 | ₹1,777.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 26.4% under the year's high ₹2,753.10 (2025-11-10) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 38.8% from ₹1,460.00 (2026-03-30) to ₹2,026.00 (2026-11-02) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 6.2%; the stock's usual weekly range 10.4%); ranges 11.1%, 2.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-20) traded 57.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 15.3% from the left peak ₹2,026.00 (2026-11-02) to the low ₹1,716.30 (2026-11-25) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 15.3% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 15.3% against the Nifty 500's 1.4% over the same weeks: 10.8x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 4 of the cup's 5 weekly closes (80.0%) in its lower third (≤ ₹1,819.53) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 1.2 months, 2026-11-02 to 2026-12-08 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-12-02 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,762.00 on 2026-12-07, 0.5% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 42.2% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,762.00 against the base's midpoint ₹1,871.15 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,762.00 against the 10-week average ₹1,826.15 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 9.1% from the pivot ₹1,938.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,938.00 is 4.3% below the left peak ₹2,026.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 15.3% down from the top, 0.8 months from the start (2026-11-02) to the low (2026-11-25) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 5.2 weeks, 2026-11-02 to 2026-12-08 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-08), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 95 (first third = 100); -5.4% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 28.3% over 17 weeks (2026-08-14 → 2026-12-08) and has improved for 0 weeks since; still 28.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -2.2%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -16.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-02 | Flat base forming for 26 sessions; pivot ₹2,026.00 is 14.0% above the last close ₹1,777.50 | no | clear uptrend, flat depth, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-07-03 | Breakout on 2026-08-13 over the pivot ₹2,200.00 on volume +2852.3% vs normal; last close ₹1,777.50, -19.2% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, on top, market new lows, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-04-10 | Breakout on 2026-06-23 over the pivot ₹1,972.00 on volume +818.6% vs normal; last close ₹1,777.50, -9.9% from the pivot | no | clear uptrend, vs market, base length, shakeout, upper half, above 10wk, no wedge, handle drop, three bottoms, rs recovery, rs outperform |
| Flat base | 2026-04-10 | Breakout on 2026-06-23 over the pivot ₹1,979.90 on volume +818.6% vs normal; last close ₹1,777.50, -10.2% from the pivot | no | clear uptrend, flat depth, three bottoms, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
