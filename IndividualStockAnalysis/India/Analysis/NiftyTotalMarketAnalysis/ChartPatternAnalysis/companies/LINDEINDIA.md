# LINDEINDIA — Linde India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 16 sessions; pivot ₹7,099.00 is 10.6% above the last close ₹6,416.00.** Does not qualify — fails prior uptrend, rounded, upper half, above 10wk, rs recovery, rs outperform.

![weekly chart with the general market](../charts/LINDEINDIA.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +8.3%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1999-06-16 (27.5 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.49x the average day of the 10 weeks before them — lighter — week by week 0.47x → 0.62x → 0.24x (mixed), while the price went -8.1%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (39,018 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 18,196 | 0.47x | -5.6% |
| 2026-12-11 | 5 | 24,146 | 0.62x | -2.8% |
| 2026-12-15 (in progress) | 2 | 9,422 | 0.24x | +0.2% |
| **The 3 weeks** | 12 | 19,212 | **0.49x** | **-8.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹6,416.00 | ₹8,049.00 | ₹5,544.00 | 20.3% | ₹6,413.10 | ₹6,624.38 | 36,572 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹7,319.50 | 2026-08-04 | ₹7,319.50 |
| cup low −24% ₹5,544.00 | 2026-10-30 | ₹5,544.00 |
| Pivot | 2026-11-23 | ₹7,099.00 |
| Last close | 2026-12-15 | ₹6,416.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 9.1% under the year's high ₹8,049.00 (2026-05-07); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 29.0% from ₹5,673.00 (2025-11-18) to ₹7,319.50 (2026-08-04) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.1%; the stock's usual weekly range 5.1%); ranges 4.5%, 7.1%, 7.6%, 7.0%, 4.5%, 2.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 46.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-27); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 24.3% from the left peak ₹7,319.50 (2026-08-04) to the low ₹5,544.00 (2026-10-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 24.3% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 24.3% against the Nifty 500's 9.8% over the same weeks: 2.5x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 3 of the cup's 14 weekly closes (21.4%) in its lower third (≤ ₹6,135.83) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.4 months, 2026-08-04 to 2026-12-15 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 16 sessions (3.2 weeks) from 2026-11-23 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹6,340.00 on 2026-12-10, 3.5% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 47.0% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹6,340.00 against the base's midpoint ₹6,431.75 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹6,340.00 against the 10-week average ₹6,373.55 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 10.7% from the pivot ₹7,099.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹7,099.00 is 3.0% below the left peak ₹7,319.50 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 24.3% down from the top, 2.9 months from the start (2026-08-04) to the low (2026-10-30) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 18.4 weeks, 2026-08-04 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 2 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-09), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 98 (first third = 100); -11.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 25.9% over 30 weeks (2026-04-02 → 2026-10-30) and has improved for 7 weeks since; still 23.9% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -7.6%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -7.9% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-06 | Flat base forming for 27 sessions; pivot ₹7,099.00 is 10.6% above the last close ₹6,416.00 | no | clear uptrend, prior uptrend, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-03-17 | Breakout on 2026-05-07 over the pivot ₹7,677.00 on volume +276.6% vs normal; last close ₹6,416.00, -16.4% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend |
| Saucer with handle | 2025-05-28 | Breakout on 2026-03-12 over the pivot ₹6,980.00 on volume +197.3% vs normal; last close ₹6,416.00, -8.1% from the pivot — since fallen below the base's last low | no | clear uptrend, saucer shallow, vs market, upper half, rs recovery |
| Base on top of base | 2026-02-10 | Breakout on 2026-03-12 over the pivot ₹6,980.00 on volume +197.3% vs normal; last close ₹6,416.00, -8.1% from the pivot | no | clear uptrend, prior uptrend, rs recovery |
| Ascending base | 2025-11-20 | Breakout on 2026-03-12 over the pivot ₹6,907.00 on volume +197.3% vs normal; last close ₹6,416.00, -7.1% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks, rs recovery |
| Cup with handle | 2025-09-17 | Breakout on 2026-02-10 over the pivot ₹6,332.00 on volume +1980.7% vs normal; last close ₹6,416.00, +1.3% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, handle length, upper half, above 10wk, no wedge, rs recovery, rs outperform |
| Double bottom | 2025-09-17 | Breakout on 2026-02-10 over the pivot ₹6,332.00 on volume +1980.7% vs normal; last close ₹6,416.00, +1.3% from the pivot | no | clear uptrend, prior uptrend, vs market, second bottom, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
