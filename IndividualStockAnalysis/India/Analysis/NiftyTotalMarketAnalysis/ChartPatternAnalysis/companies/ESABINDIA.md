# ESABINDIA — ESAB INDIA LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 7 sessions; pivot ₹5,325.00 is 4.2% above the last close ₹5,110.00.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk, rs recovery, rs outperform.

![weekly chart with the general market](../charts/ESABINDIA.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 634). Its size segment is the Nifty Microcap 250. Over the last year: the stock -12.5%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-11-01 (31.1 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.49x the average day of the 10 weeks before them — lighter — week by week 0.61x → 0.45x → 0.29x (falling), while the price went -3.6%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (3,853 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 2,336 | 0.61x | -2.7% |
| 2026-12-11 | 5 | 1,727 | 0.45x | +0.1% |
| 2026-12-15 (in progress) | 2 | 1,116 | 0.29x | -1.0% |
| **The 3 weeks** | 12 | 1,879 | **0.49x** | **-3.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹5,110.00 | ₹7,319.50 | ₹4,901.50 | 30.2% | ₹5,212.75 | ₹5,620.87 | 3,413 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹5,625.00 | 2026-11-04 | ₹5,625.00 |
| cup low −12% ₹4,939.00 | 2026-11-08 | ₹4,939.00 |
| Pivot | 2026-12-07 | ₹5,325.00 |
| Last close | 2026-12-15 | ₹5,110.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 23.2% under the year's high ₹7,319.50 (2026-05-07) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 19.4% from ₹4,710.00 (2025-11-07) to ₹5,625.00 (2026-11-04) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 4 (range ≤ 3.8%; the stock's usual weekly range 6.3%); ranges 4.8%, 3.5%, 4.3%, 1.9% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-11) traded 44.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13); 1 such down week(s) (2026-11-08) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 12.2% from the left peak ₹5,625.00 (2026-11-04) to the low ₹4,939.00 (2026-11-08) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 12.2% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 12.2% while the Nifty 500 did not fall at all over the same weeks | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 4 weekly closes (50.0%) in its lower third (≤ ₹5,167.67) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.3 months, 2026-11-04 to 2026-12-15 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 7 sessions (1.4 weeks) from 2026-12-07 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹5,100.00 on 2026-12-15, 0.6% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 35.6% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹5,100.00 against the base's midpoint ₹5,282.00 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹5,100.00 against the 10-week average ₹5,212.75 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 4.2% from the pivot ₹5,325.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹5,325.00 is 5.3% below the left peak ₹5,625.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 12.2% down from the top, 0.1 months from the start (2026-11-04) to the low (2026-11-08) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 5.8 weeks, 2026-11-04 to 2026-12-15 — a square box (4–7 weeks, 12.2% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-11-08, 2026-12-11), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 101 then 98 (first third = 100); -1.7% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 32.2% over 30 weeks (2026-05-22 → 2026-12-15) and has improved for 0 weeks since; still 32.2% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -11.3%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -1.7% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-05-07 | Right side of the W forming for 153 sessions; pivot ₹6,471.00 is 26.6% above the last close ₹5,110.00 | no | vs market, base length, rs in base, rs recovery, rs outperform |
| Flat base | 2026-11-04 | Flat base forming for 29 sessions; pivot ₹5,625.00 is 10.1% above the last close ₹5,110.00 | no | clear uptrend, prior uptrend, rs recovery, rs outperform |
| Flat base | 2026-07-20 | Breakout on 2026-08-12 over the pivot ₹5,983.00 on volume +1909.0% vs normal; last close ₹5,110.00, -14.6% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat length, consolidation, rs recovery |
| Double bottom | 2026-02-11 | Breakout on 2026-04-17 over the pivot ₹5,654.50 on volume -31.7% vs normal; last close ₹5,110.00, -9.6% from the pivot (another base of the same kind, from 2025-12-11, broke out the same day) | no | base length, second bottom, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
