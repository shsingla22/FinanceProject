# BRIGADE — Brigade Enterprises Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 14 sessions; pivot ₹644.50 is 8.5% above the last close ₹593.75.** Does not qualify — fails clear uptrend, vs market, base length, shakeout, rs recovery.

![weekly chart with the general market](../charts/BRIGADE.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -7.5%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2007-12-31 (19.0 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.76x the average day of the 10 weeks before them — about the same — week by week 0.82x → 0.87x → 0.34x (mixed), while the price went -3.9%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (509,469 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 419,047 | 0.82x | -2.5% |
| 2026-12-11 | 5 | 440,864 | 0.87x | -1.5% |
| 2026-12-15 (in progress) | 2 | 172,764 | 0.34x | +0.1% |
| **The 3 weeks** | 12 | 387,090 | **0.76x** | **-3.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹593.75 | ₹735.00 | ₹450.75 | 19.2% | ₹574.10 | ₹572.90 | 518,773 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹636.05 | 2026-10-15 | ₹636.05 |
| cup low −19% ₹515.05 | 2026-10-30 | ₹515.05 |
| Pivot | 2026-11-26 | ₹644.50 |
| Last close | 2026-12-15 | ₹593.75 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 20.7% under the year's high ₹802.01 (2025-10-31) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 41.1% from ₹450.75 (2026-03-23) to ₹636.05 (2026-10-15) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 4.3%; the stock's usual weekly range 7.1%); ranges 7.8%, 12.6%, 7.4%, 7.3%, 3.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 21.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-27); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 19.0% from the left peak ₹636.05 (2026-10-15) to the low ₹515.05 (2026-10-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 19.0% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 19.0% against the Nifty 500's 3.8% over the same weeks: 5.0x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 3 of the cup's 6 weekly closes (50.0%) in its lower third (≤ ₹555.38) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.0 months, 2026-10-15 to 2026-12-15 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 14 sessions (2.8 weeks) from 2026-11-26 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹583.05 on 2026-12-15, -1.0% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 59.6% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹583.05 against the base's midpoint ₹575.55 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹583.05 against the 10-week average ₹574.10 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 9.5% from the pivot ₹644.50 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹644.50 is -1.3% ABOVE the left peak ₹636.05 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 19.0% down from the top, 0.5 months from the start (2026-10-15) to the low (2026-10-30) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 8.4 weeks, 2026-10-15 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 100 (first third = 100); -5.0% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 22.7% over 10 weeks (2026-09-04 → 2026-11-13) and has improved for 5 weeks since; still 18.0% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +15.7%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +3.6% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-04 | Right side of the W forming for 69 sessions; pivot ₹644.50 is 8.5% above the last close ₹593.75 | no | clear uptrend, vs market, second bottom, shakeout, upper half, rs recovery |
| Flat base | 2026-10-15 | Flat base forming for 42 sessions; pivot ₹644.50 is 8.5% above the last close ₹593.75 | no | clear uptrend, flat depth, sideways, rs recovery |
| Base on top of base | 2026-09-03 | Second base forming for 70 sessions; pivot ₹735.00 is 23.8% above the last close ₹593.75 | no | clear uptrend, short advance, on top, rs recovery |
| Ascending base | 2026-03-18 | Breakout on 2026-08-20 over the pivot ₹612.00 on volume +75.0% vs normal; last close ₹593.75, -3.0% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, higher lows, rs recovery, rs outperform |
| Cup with handle | 2026-05-06 | Breakout on 2026-08-10 over the pivot ₹595.95 on volume +117.8% vs normal; last close ₹593.75, -0.4% from the pivot | no | clear uptrend, vs market, handle length, upper half, above 10wk, no wedge, handle drop, rs recovery |
| Flat base | 2026-06-17 | Breakout on 2026-08-10 over the pivot ₹595.95 on volume +117.8% vs normal; last close ₹593.75, -0.4% from the pivot | no | clear uptrend, flat depth, rs recovery |
| Cup with handle | 2026-06-17 | Breakout on 2026-07-31 over the pivot ₹578.00 on volume +8.7% vs normal; last close ₹593.75, +2.7% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, breakout volume, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
