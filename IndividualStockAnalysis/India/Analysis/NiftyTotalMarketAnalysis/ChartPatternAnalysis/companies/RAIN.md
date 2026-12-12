# RAIN — Rain Industries Ltd

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-10-14 over the pivot ₹224.70 on volume +195.5% vs normal; last close ₹164.87, -26.6% from the pivot — since fallen below the base's last low.** Does not qualify — fails vs market, rounded, base length, upper half, above 10wk, consolidation.

**§11:** -26.6% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/RAIN.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +52.9%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2008-03-03 (18.8 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.72x the average day of the 10 weeks before them — lighter — week by week 0.62x → 0.83x → 0.64x (mixed), while the price went +1.4%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (4,083,798 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 2,525,109 | 0.62x | +0.5% |
| 2026-12-04 | 5 | 3,407,238 | 0.83x | -3.8% |
| 2026-12-08 (in progress) | 2 | 2,596,856 | 0.64x | +4.9% |
| **The 3 weeks** | 11 | 2,939,122 | **0.72x** | **+1.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹164.87 | ₹252.00 | ₹99.90 | 34.6% | ₹182.19 | ₹196.42 | 3,844,390 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹230.00 | 2026-09-09 | ₹230.00 |
| cup low −17% ₹191.04 | 2026-09-16 | ₹191.04 |
| Pivot | 2026-09-23 | ₹224.70 |
| Breakout | 2026-10-14 | ₹237.08 |
| Last close | 2026-12-08 | ₹164.87 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 8.7% under the year's high ₹252.00 (2026-08-07); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 130.2% from ₹99.90 (2025-12-09) to ₹230.00 (2026-09-09) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 5.5%; the stock's usual weekly range 9.2%); ranges 7.9%, 7.3%, 6.8%, 11.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-18) traded 74.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 16.9% from the left peak ₹230.00 (2026-09-09) to the low ₹191.04 (2026-09-16) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 16.9% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 16.9% against the Nifty 500's 2.1% over the same weeks: 8.1x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 0 of the cup's 3 weekly closes (0.0%) in its lower third (≤ ₹204.03) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.1 months, 2026-09-09 to 2026-10-14 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 14 sessions (2.8 weeks) from 2026-09-23 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹204.76 on 2026-10-01, 4.4% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 50.6% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹204.76 against the base's midpoint ₹210.52 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹204.76 against the 10-week average ₹212.89 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs rising | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 8.9% from the pivot ₹224.70 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹224.70 is 2.3% below the left peak ₹230.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +195.5% against the 50-day average on 2026-10-14 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹237.08, +5.5% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 16.9% down from the top, 0.2 months from the start (2026-09-09) to the low (2026-09-16) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.6 weeks, 2026-09-09 to 2026-10-13 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-09-18), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 104 then 107 (first third = 100); +5.3% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-10-13) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-10-13: the stock +79.1%, the Nifty 500 -1.1% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +7.2% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-07 | Breakout on 2026-10-14 over the pivot ₹224.70 on volume +195.5% vs normal; last close ₹164.87, -26.6% from the pivot — since fallen below the base's last low | no | vs market, base length, upper half, above 10wk |
| Flat base | 2026-09-09 | Breakout on 2026-10-14 over the pivot ₹230.00 on volume +195.5% vs normal; last close ₹164.87, -28.3% from the pivot — since fallen below the base's last low | no | flat length, flat depth, consolidation |
| Cup with handle | 2026-06-15 | Breakout on 2026-07-21 over the pivot ₹218.90 on volume +14.8% vs normal; last close ₹164.87, -24.7% from the pivot — since fallen below the base's last low | no | vs market, base length, breakout volume, consolidation |
| Base on top of base | 2026-06-02 | Breakout on 2026-07-21 over the pivot ₹218.90 on volume +14.8% vs normal; last close ₹164.87, -24.7% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, market new lows, breakout volume |
| Cup with handle | 2026-02-10 | Breakout on 2026-05-25 over the pivot ₹169.00 on volume +460.7% vs normal; last close ₹164.87, -2.4% from the pivot | no | clear uptrend, vs market |
| Ascending base | 2025-12-19 | Breakout on 2026-05-25 over the pivot ₹169.00 on volume +460.7% vs normal; last close ₹164.87, -2.4% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks |
| Cup with handle | 2025-08-07 | Breakout on 2026-01-29 over the pivot ₹155.30 on volume +1129.9% vs normal; last close ₹164.87, +6.2% from the pivot | no | clear uptrend, vs market, rounded, upper half, handle drop, rs recovery, rs outperform |
| Flat base | 2026-01-06 | Breakout on 2026-01-29 over the pivot ₹155.30 on volume +1129.9% vs normal; last close ₹164.87, +6.2% from the pivot | no | clear uptrend, flat length, flat depth, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
