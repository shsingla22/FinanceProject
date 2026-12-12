# PFOCUS — Prime Focus Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Saucer with handle: Handle forming for 52 sessions; pivot ₹362.80 is 47.6% above the last close ₹245.81.** Does not qualify — fails saucer shallow, vs market, handle length, upper half, above 10wk, handle drop, rs outperform.

![weekly chart with the general market](../charts/PFOCUS.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +37.0%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2006-06-20 (20.5 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.85x the average day of the 10 weeks before them — about the same — week by week 0.81x → 0.85x → 0.93x (rising), while the price went -2.7%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (4,882,419 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 3,974,775 | 0.81x | -6.0% |
| 2026-12-04 | 5 | 4,136,629 | 0.85x | -0.7% |
| 2026-12-08 (in progress) | 2 | 4,525,472 | 0.93x | +4.2% |
| **The 3 weeks** | 11 | 4,148,472 | **0.85x** | **-2.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹245.81 | ₹367.00 | ₹173.21 | 33.0% | ₹264.03 | ₹270.79 | 4,757,683 |

## The pattern: Saucer with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹367.00 | 2026-04-17 | ₹367.00 |
| saucer low −45% ₹202.54 | 2026-06-24 | ₹202.54 |
| Pivot | 2026-09-23 | ₹362.80 |
| Last close | 2026-12-08 | ₹245.81 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 314.9% from ₹88.45 (2025-04-09) to ₹367.00 (2026-04-17) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 7.0%; the stock's usual weekly range 11.7%); ranges 11.5%, 9.8%, 17.7%, 10.5%, 10.7%, 9.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-25) traded 30.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-17, 2026-08-21, 2026-09-18, 2026-10-16); 4 such down week(s) (2026-07-31, 2026-09-25, 2026-10-01, 2026-10-09) | ❌ **fail** |
| Saucer · core | A saucer stretches over a longer period of time than a cup (3–6 months). | 7.7 months, 2026-04-17 to 2026-12-08 | ✅ pass |
| Saucer · core | … making the pattern shallower. | 44.8% from the left peak ₹367.00 (2026-04-17) to the low ₹202.54 (2026-06-24) | ❌ **fail** |
| Saucer · core | The bottom of the saucer should be a rounded U rather than a narrow V. | 9 of the saucer's 22 weekly closes (40.9%) in its lower third (≤ ₹257.36) | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 44.8% against the Nifty 500's 4.7% over the same weeks: 9.5x | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 52 sessions (10.4 weeks) from 2026-09-23 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹222.20 on 2026-12-01, 27.4% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 237.9% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹222.20 against the base's midpoint ₹284.77 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹222.20 against the 10-week average ₹269.96 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 38.8% from the pivot ₹362.80 (a big base: up to 15.0% allowed) | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹362.80 is 1.1% below the left peak ₹367.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 44.8% down from the top, 2.2 months from the start (2026-04-17) to the low (2026-06-24) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 32.2 weeks, 2026-04-17 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 2 down week(s) on 2x+ the 10-week average volume (2026-09-25, 2026-10-09); 3 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-05-22), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 111 then 102 (first third = 100); -32.9% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 42.6% over 12 weeks (2026-04-02 → 2026-06-25) and has improved for 24 weeks since; still 36.0% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -0.7%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -23.1% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-07-29 | Breakout on 2026-09-17 over the pivot ₹333.60 on volume +562.2% vs normal; last close ₹245.81, -26.3% from the pivot — since fallen below the base's last low | no | clear uptrend, flat depth |
| Double bottom | 2026-07-29 | Breakout on 2026-09-08 over the pivot ₹308.40 on volume +184.3% vs normal; last close ₹245.81, -20.3% from the pivot | no | clear uptrend, vs market, base length, second bottom, consolidation, rs recovery |
| Cup with handle | 2026-02-19 | Breakout on 2026-03-24 over the pivot ₹288.80 on volume +17.2% vs normal; last close ₹245.81, -14.9% from the pivot — since fallen below the base's last low | no | vs market, rounded, base length, upper half, handle drop, breakout volume, consolidation |
| Double bottom | 2026-02-19 | Breakout on 2026-03-24 over the pivot ₹288.80 on volume +17.2% vs normal; last close ₹245.81, -14.9% from the pivot | no | base length, breakout volume |
| Flat base | 2026-02-19 | Breakout on 2026-03-24 over the pivot ₹294.00 on volume +17.2% vs normal; last close ₹245.81, -16.4% from the pivot | no | flat length, flat depth, breakout volume, consolidation |
| Base on top of base | 2025-12-24 | Breakout on 2026-02-03 over the pivot ₹250.00 on volume +39.3% vs normal; last close ₹245.81, -1.7% from the pivot | no | short advance, breakout volume, consolidation |
| Flat base | 2025-10-31 | Breakout on 2025-12-10 over the pivot ₹197.00 on volume +918.8% vs normal; last close ₹245.81, +24.8% from the pivot | no | flat depth |
| Base on top of base | 2025-09-09 | Breakout on 2025-12-10 over the pivot ₹203.70 on volume +918.8% vs normal; last close ₹245.81, +20.7% from the pivot | no | clear uptrend, market new lows |
| Double bottom | 2025-09-24 | Breakout on 2025-12-09 over the pivot ₹191.80 on volume +138.9% vs normal; last close ₹245.81, +28.2% from the pivot | no | vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
