# ITI — ITI Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 11 sessions; pivot ₹284.93 is 7.7% above the last close ₹264.50.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, shakeout, upper half, no wedge, rs recovery, rs outperform.

![weekly chart with the general market](../charts/ITI.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -13.5%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2003-09-15 (23.2 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 3.80x the average day of the 10 weeks before them — heavier — week by week 8.47x → 1.41x → 0.42x (falling), while the price went +7.6%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,768,006 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 14,978,846 | 8.47x | +4.6% |
| 2026-12-04 | 5 | 2,492,494 | 1.41x | +1.7% |
| 2026-12-08 (in progress) | 2 | 749,040 | 0.42x | +1.3% |
| **The 3 weeks** | 11 | 6,715,994 | **3.80x** | **+7.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹264.50 | ₹331.75 | ₹210.76 | 20.3% | ₹246.17 | ₹269.69 | 3,112,959 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹296.25 | 2026-08-10 | ₹296.25 |
| cup low −29% ₹210.76 | 2026-10-26 | ₹210.76 |
| Pivot | 2026-11-23 | ₹284.93 |
| Last close | 2026-12-08 | ₹264.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 20.5% under the year's high ₹372.85 (2025-10-08) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 25.0% from ₹237.00 (2026-03-30) to ₹296.25 (2026-08-10) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.1%; the stock's usual weekly range 6.9%); ranges 26.2%, 9.6%, 5.6%, 14.6%, 9.1%, 3.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 8.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-13, 2026-11-27); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 28.9% from the left peak ₹296.25 (2026-08-10) to the low ₹210.76 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 28.9% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 28.9% against the Nifty 500's 9.8% over the same weeks: 3.0x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 13 weekly closes (15.4%) in its lower third (≤ ₹239.26) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 3.9 months, 2026-08-10 to 2026-12-08 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 11 sessions (2.2 weeks) from 2026-11-23 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹253.15 on 2026-11-30, -2.3% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 72.0% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹253.15 against the base's midpoint ₹253.50 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹253.15 against the 10-week average ₹243.28 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 11.2% from the pivot ₹284.93 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹284.93 is 3.8% below the left peak ₹296.25 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 28.9% down from the top, 2.5 months from the start (2026-08-10) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 16.6 weeks, 2026-08-10 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 3 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 92 then 93 (first third = 100); -7.2% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 26.9% over 19 weeks (2026-06-19 → 2026-10-30) and has improved for 6 weeks since; still 19.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -10.7%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +10.4% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-11-23 | Handle forming for 6 sessions; pivot ₹276.80 is 4.7% above the last close ₹264.50 | no | clear uptrend, depth, vs market, rounded, base length, shakeout, upper half, consolidation, rs recovery, rs outperform |
| Base on top of base | 2026-11-03 | Second base forming for 25 sessions; pivot ₹284.93 is 7.7% above the last close ₹264.50 (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows, rs recovery, rs outperform |
| Flat base | 2026-09-30 | Breakout on 2026-11-03 over the pivot ₹261.90 on volume +4911.9% vs normal; last close ₹264.50, +1.0% from the pivot | no | clear uptrend, prior uptrend, flat length, flat depth, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-04-22 | Breakout on 2026-06-18 over the pivot ₹310.80 on volume -49.6% vs normal; last close ₹264.50, -14.9% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume, rs recovery |
| Double bottom | 2025-12-19 | Breakout on 2026-04-22 over the pivot ₹297.70 on volume +439.8% vs normal; last close ₹264.50, -11.2% from the pivot | no | clear uptrend, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
