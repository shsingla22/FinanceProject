# HCLTECH — HCL Technologies Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Saucer with handle: Handle forming for 5 sessions; pivot ₹1,604.80 is 5.0% above the last close ₹1,528.80.** Does not qualify — fails saucer shallow, vs market, heavy selling.

![weekly chart with the general market](../charts/HCLTECH.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -7.8%, Nifty 500 +2.9%, Nifty 100 +1.6%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2000-01-06 (26.9 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.08x the average day of the 10 weeks before them — about the same — week by week 0.94x → 1.39x → 0.68x (mixed), while the price went +7.4%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (3,984,966 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 3,746,576 | 0.94x | +1.0% |
| 2026-12-11 | 5 | 5,535,523 | 1.39x | +6.8% |
| 2026-12-15 (in progress) | 2 | 2,694,595 | 0.68x | -0.5% |
| **The 3 weeks** | 12 | 4,316,641 | **1.08x** | **+7.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,528.80 | ₹1,780.10 | ₹1,030.00 | 14.1% | ₹1,432.25 | ₹1,297.66 | 4,234,525 |

## The pattern: Saucer with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,780.10 | 2026-02-03 | ₹1,780.10 |
| saucer low −42% ₹1,030.00 | 2026-07-01 | ₹1,030.00 |
| Pivot | 2026-12-09 | ₹1,604.80 |
| Last close | 2026-12-15 | ₹1,528.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 36.6% from ₹1,302.75 (2025-04-07) to ₹1,780.10 (2026-02-03) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 2.4%; the stock's usual weekly range 4.1%); ranges 10.2%, 3.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-11) traded 59.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-17, 2026-10-16); 0 such down week(s) | ✅ pass |
| Saucer · core | A saucer stretches over a longer period of time than a cup (3–6 months). | 10.3 months, 2026-02-03 to 2026-12-15 | ✅ pass |
| Saucer · core | … making the pattern shallower. | 42.1% from the left peak ₹1,780.10 (2026-02-03) to the low ₹1,030.00 (2026-07-01) | ❌ **fail** |
| Saucer · core | The bottom of the saucer should be a rounded U rather than a narrow V. | 19 of the saucer's 45 weekly closes (42.2%) in its lower third (≤ ₹1,280.03) | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 42.1% against the Nifty 500's 13.7% over the same weeks: 3.1x | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-12-09 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,505.90 on 2026-12-15, 1.6% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 69.8% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,505.90 against the base's midpoint ₹1,405.05 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,505.90 against the 10-week average ₹1,432.25 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 6.2% from the pivot ₹1,604.80 (a big base: up to 15.0% allowed) | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,604.80 is 9.8% below the left peak ₹1,780.10 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 42.1% down from the top, 4.9 months from the start (2026-02-03) to the low (2026-07-01) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 42.8 weeks, 2026-02-03 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 2 down week(s) on 2x+ the 10-week average volume (2026-02-27, 2026-04-24); 1 up week(s) on such volume | ❌ **fail** |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-04-24), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 89 then 99 (first third = 100); -7.1% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 36.7% over 22 weeks (2026-01-23 → 2026-06-25) and has improved for 25 weeks since; still 16.0% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +36.6%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +2.9% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-11-06 | Breakout on 2026-12-07 over the pivot ₹1,468.60 on volume +75.6% vs normal; last close ₹1,528.80, +4.1% from the pivot | no | clear uptrend, depth, vs market, rounded, base length, upper half |
| Base on top of base | 2026-10-21 | Breakout on 2026-12-07 over the pivot ₹1,469.00 on volume +75.6% vs normal; last close ₹1,528.80, +4.1% from the pivot (the same base also meets the ascending base and flat base rules) | no | clear uptrend, market new lows |
| Cup with handle | 2026-04-15 | Breakout on 2026-10-16 over the pivot ₹1,379.80 on volume +117.0% vs normal; last close ₹1,528.80, +10.8% from the pivot | no | clear uptrend, prior uptrend, vs market, handle length, upper half, above 10wk, handle drop, rs recovery, rs outperform |
| Base on top of base | 2026-08-03 | Breakout on 2026-10-16 over the pivot ₹1,379.80 on volume +117.0% vs normal; last close ₹1,528.80, +10.8% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, rs recovery, rs outperform |
| Double bottom | 2026-08-11 | Breakout on 2026-10-13 over the pivot ₹1,290.00 on volume +845.5% vs normal; last close ₹1,528.80, +18.5% from the pivot | no | clear uptrend, base length, rs recovery, rs outperform |
| Flat base | 2026-06-02 | Breakout on 2026-07-24 over the pivot ₹1,257.00 on volume +52.6% vs normal; last close ₹1,528.80, +21.6% from the pivot | no | clear uptrend, prior uptrend, flat depth, rs recovery, rs outperform |
| Double bottom | 2026-06-02 | Breakout on 2026-07-13 over the pivot ₹1,173.60 on volume +131.7% vs normal; last close ₹1,528.80, +30.3% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, consolidation, rs recovery, rs outperform |
| Flat base | 2025-12-08 | Breakout on 2026-01-16 over the pivot ₹1,697.60 on volume +25.5% vs normal; last close ₹1,528.80, -9.9% from the pivot — since fallen below the base's last low | no | clear uptrend, breakout volume, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
