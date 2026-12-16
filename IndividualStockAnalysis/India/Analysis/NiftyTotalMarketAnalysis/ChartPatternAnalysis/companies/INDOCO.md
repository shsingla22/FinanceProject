# INDOCO — INDOCO REMEDIES LTD.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 8 sessions; pivot ₹253.45 is 7.7% above the last close ₹235.26.** Does not qualify — fails clear uptrend, depth, vs market, rounded, base length, shakeout, upper half, consolidation, rs outperform.

![weekly chart with the general market](../charts/INDOCO.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,117). It ranks 1,117 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -1.8%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2005-01-14 (21.9 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.83x the average day of the 10 weeks before them — about the same — week by week 1.52x → 0.34x → 0.36x (mixed), while the price went +0.9%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,288,127 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 1,960,668 | 1.52x | +5.1% |
| 2026-12-11 | 5 | 433,176 | 0.34x | -3.1% |
| 2026-12-15 (in progress) | 2 | 458,106 | 0.36x | -0.9% |
| **The 3 weeks** | 12 | 1,073,786 | **0.83x** | **+0.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹235.26 | ₹287.80 | ₹162.19 | 18.3% | ₹231.09 | ₹236.17 | 1,012,196 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹254.00 | 2026-11-18 | ₹254.00 |
| cup low −11% ₹225.92 | 2026-12-01 | ₹225.92 |
| Pivot | 2026-12-04 | ₹253.45 |
| Last close | 2026-12-15 | ₹235.26 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 11.7% under the year's high ₹287.80 (2026-09-02) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 56.6% from ₹162.19 (2026-03-30) to ₹254.00 (2026-11-18) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 4.9%; the stock's usual weekly range 8.1%); ranges 11.2%, 5.4%, 6.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 6.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 11.1% from the left peak ₹254.00 (2026-11-18) to the low ₹225.92 (2026-12-01) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 11.1% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 11.1% against the Nifty 500's 1.4% over the same weeks: 7.8x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 3 weekly closes (66.7%) in its lower third (≤ ₹235.28) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.9 months, 2026-11-18 to 2026-12-15 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 8 sessions (1.6 weeks) from 2026-12-04 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹233.21 on 2026-12-14, -1.1% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 18.9% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹233.21 against the base's midpoint ₹239.96 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹233.21 against the 10-week average ₹231.01 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 8.0% from the pivot ₹253.45 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹253.45 is 0.2% below the left peak ₹254.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 11.1% down from the top, 0.4 months from the start (2026-11-18) to the low (2026-12-01) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.8 weeks, 2026-11-18 to 2026-12-15 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 103 then 100 (first third = 100); +0.9% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 19.1% over 5 weeks (2026-10-01 → 2026-11-08) and has improved for 6 weeks since; still 15.6% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -1.8%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +4.3% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-02 | Right side of the W forming for 71 sessions; pivot ₹284.77 is 21.0% above the last close ₹235.26 | no | clear uptrend, vs market, rs in base, rs outperform |
| Flat base | 2026-11-18 | Flat base forming for 19 sessions; pivot ₹254.00 is 8.0% above the last close ₹235.26 | no | clear uptrend, flat length, consolidation, rs outperform |
| Cup with handle | 2026-05-07 | Breakout on 2026-09-02 over the pivot ₹268.00 on volume +7804.9% vs normal; last close ₹235.26, -12.2% from the pivot | no | clear uptrend, vs market, upper half, above 10wk, no wedge, handle drop, rs recovery |
| Flat base | 2026-06-12 | Breakout on 2026-09-02 over the pivot ₹268.00 on volume +7804.9% vs normal; last close ₹235.26, -12.2% from the pivot | no | clear uptrend, flat depth, rs recovery |
| Cup with handle | 2026-02-03 | Breakout on 2026-05-06 over the pivot ₹227.85 on volume +178.3% vs normal; last close ₹235.26, +3.3% from the pivot | no | clear uptrend, vs market, rounded, upper half, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
