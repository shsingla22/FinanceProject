# HERITGFOOD — Heritage Foods Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 20 sessions; pivot ₹394.20 is 11.3% above the last close ₹354.20.** Does not qualify — fails clear uptrend, vs market, rounded, base length, upper half, above 10wk, rs in base.

![weekly chart with the general market](../charts/HERITGFOOD.png)

**The market around it.** It ranks 937 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -23.9%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1996-11-27 (30.0 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.53x the average day of the 10 weeks before them — lighter — week by week 0.45x → 0.64x → 0.42x (mixed), while the price went -4.3%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (249,605 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 113,300 | 0.45x | -1.6% |
| 2026-12-11 | 5 | 159,323 | 0.64x | -0.5% |
| 2026-12-15 (in progress) | 2 | 105,628 | 0.42x | -2.3% |
| **The 3 weeks** | 12 | 131,198 | **0.53x** | **-4.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹354.20 | ₹480.00 | ₹292.55 | 26.2% | ₹370.17 | ₹362.95 | 212,936 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹429.25 | 2026-10-15 | ₹429.25 |
| cup low −23% ₹332.55 | 2026-10-26 | ₹332.55 |
| Pivot | 2026-11-17 | ₹394.20 |
| Last close | 2026-12-15 | ₹354.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 14.8% under the year's high ₹503.80 (2025-10-28) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 46.7% from ₹292.55 (2026-03-30) to ₹429.25 (2026-10-15) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 4.6%, 5.6%, 5.5%, 4.1%, 5.6%, 4.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 56.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 22.5% from the left peak ₹429.25 (2026-10-15) to the low ₹332.55 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 22.5% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.5% against the Nifty 500's 3.8% over the same weeks: 6.0x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 4 weekly closes (50.0%) in its lower third (≤ ₹364.78) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.0 months, 2026-10-15 to 2026-12-15 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 20 sessions (4.0 weeks) from 2026-11-17 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹352.20 on 2026-12-15, 5.7% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 15.6% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹352.20 against the base's midpoint ₹380.90 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹352.20 against the 10-week average ₹370.17 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 10.7% from the pivot ₹394.20 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹394.20 is 8.2% below the left peak ₹429.25 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 22.5% down from the top, 0.4 months from the start (2026-10-15) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 8.4 weeks, 2026-10-15 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 89 (first third = 100); -19.6% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 29.4% over 9 weeks (2026-01-02 → 2026-03-06) and has improved for 41 weeks since; still 24.2% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +10.3%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -9.0% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-17 | Right side of the W forming for 20 sessions; pivot ₹384.00 is 8.4% above the last close ₹354.20 | no | clear uptrend, depth, vs market, base length, rs in base |
| Flat base | 2026-11-17 | Flat base forming for 20 sessions; pivot ₹394.20 is 11.3% above the last close ₹354.20 | no | clear uptrend, flat length, rs in base |
| Base on top of base | 2026-08-24 | Breakout on 2026-09-10 over the pivot ₹392.10 on volume +339.4% vs normal; last close ₹354.20, -9.7% from the pivot | no | clear uptrend, second length, market new lows, consolidation |
| Flat base | 2026-05-11 | Breakout on 2026-08-24 over the pivot ₹387.05 on volume +39.1% vs normal; last close ₹354.20, -8.5% from the pivot | no | clear uptrend, flat depth, breakout volume |
| Cup with handle | 2026-05-11 | Breakout on 2026-08-06 over the pivot ₹352.50 on volume +352.2% vs normal; last close ₹354.20, +0.5% from the pivot (another base of the same kind, from 2026-06-25, broke out the same day) | no | clear uptrend, vs market, upper half, above 10wk, rs recovery, rs outperform |
| Double bottom | 2026-05-11 | Breakout on 2026-08-06 over the pivot ₹346.30 on volume +352.2% vs normal; last close ₹354.20, +2.3% from the pivot (another base of the same kind, from 2026-06-25, broke out the same day) | no | clear uptrend, vs market, second bottom, upper half, above 10wk, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
