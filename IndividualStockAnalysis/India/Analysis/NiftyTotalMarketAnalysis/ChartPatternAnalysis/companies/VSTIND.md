# VSTIND — VST INDUSTRIES LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 22 sessions; pivot ₹201.90 is 6.3% above the last close ₹189.96.** Does not qualify — fails clear uptrend, prior uptrend, rounded, upper half, above 10wk, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/VSTIND.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 966). It ranks 966 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -24.7%, Nifty 500 +1.6%, Nifty Microcap 250 +11.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2003-09-05 (23.3 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.67x the average day of the 10 weeks before them — lighter — week by week 0.57x → 0.82x → 0.59x (mixed), while the price went -2.0%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (133,923 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 76,221 | 0.57x | -0.1% |
| 2026-12-04 | 5 | 110,316 | 0.82x | -0.4% |
| 2026-12-11 | 5 | 78,891 | 0.59x | -1.5% |
| **The 3 weeks** | 14 | 89,351 | **0.67x** | **-2.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹189.96 | ₹286.78 | ₹184.11 | 33.8% | ₹195.08 | ₹219.67 | 123,323 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹214.70 | 2026-09-18 | ₹214.70 |
| cup low −14% ₹184.11 | 2026-11-02 | ₹184.11 |
| Pivot | 2026-11-11 | ₹201.90 |
| Last close | 2026-12-11 | ₹189.96 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 25.1% under the year's high ₹286.78 (2026-04-17) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 7.3% from ₹200.00 (2026-03-30) to ₹214.70 (2026-09-18) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 5 (range ≤ 2.3%; the stock's usual weekly range 3.8%); ranges 3.6%, 3.1%, 1.7%, 4.7%, 2.0% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 140.4% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 14.2% from the left peak ₹214.70 (2026-09-18) to the low ₹184.11 (2026-11-02) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 14.2% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.2% against the Nifty 500's 6.6% over the same weeks: 2.2x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 1 of the cup's 9 weekly closes (11.1%) in its lower third (≤ ₹194.31) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.8 months, 2026-09-18 to 2026-12-11 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 22 sessions (4.4 weeks) from 2026-11-11 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹189.45 on 2026-12-11, 3.5% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 46.3% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹189.45 against the base's midpoint ₹199.41 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹189.45 against the 10-week average ₹195.08 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 6.2% from the pivot ₹201.90 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹201.90 is 6.0% below the left peak ₹214.70 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.2% down from the top, 1.5 months from the start (2026-09-18) to the low (2026-11-02) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 11.6 weeks, 2026-09-18 to 2026-12-11 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-10-30); 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-30), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 88 (first third = 100); -14.3% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 32.3% over 34 weeks (2026-04-17 → 2026-12-11) and has improved for 0 weeks since; still 32.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock -25.9%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -7.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-18 | Right side of the W forming for 58 sessions; pivot ₹201.90 is 6.3% above the last close ₹189.96 | no | clear uptrend, prior uptrend, second bottom, rs in base, rs recovery, rs outperform |
| Flat base | 2026-09-18 | Flat base forming for 58 sessions; pivot ₹214.70 is 13.0% above the last close ₹189.96 | no | clear uptrend, prior uptrend, rs in base, rs recovery, rs outperform |
| Flat base | 2026-02-19 | Breakout on 2026-04-17 over the pivot ₹249.00 on volume +4678.1% vs normal; last close ₹189.96, -23.7% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat depth, rs recovery, rs outperform |
| Double bottom | 2026-01-01 | Breakout on 2026-02-18 over the pivot ₹246.04 on volume +47.2% vs normal; last close ₹189.96, -22.8% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, consolidation, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
