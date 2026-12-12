# MRF — MRF Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 6 sessions; pivot ₹133,960.00 is 4.2% above the last close ₹128,520.00.** Does not qualify — fails clear uptrend, prior uptrend, rounded, shakeout, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/MRF.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -16.8%, Nifty 500 +2.0%, Nifty Midcap 150 +2.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1996-09-18 (30.2 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.68x the average day of the 10 weeks before them — heavier — week by week 1.27x → 2.37x → 0.78x (mixed), while the price went -1.8%: **heavier volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (3,756 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 4,786 | 1.27x | -2.2% |
| 2026-12-04 | 5 | 8,896 | 2.37x | +0.6% |
| 2026-12-08 (in progress) | 2 | 2,928 | 0.78x | -0.2% |
| **The 3 weeks** | 11 | 6,316 | **1.68x** | **-1.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹128,520.00 | ₹155,695.00 | ₹115,190.00 | 17.4% | ₹125,042.50 | ₹127,840.83 | 4,294 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹138,990.00 | 2026-07-07 | ₹138,990.00 |
| cup low −17% ₹115,190.00 | 2026-10-29 | ₹115,190.00 |
| Pivot | 2026-12-01 | ₹133,960.00 |
| Last close | 2026-12-08 | ₹128,520.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 15.0% under the year's high ₹163,600.00 (2025-10-24) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 13.9% from ₹122,000.00 (2026-05-29) to ₹138,990.00 (2026-07-07) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 2.7%; the stock's usual weekly range 4.5%); ranges 9.9%, 4.2%, 2.8%, 3.0%, 4.4%, 1.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 57.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-13, 2026-12-04); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 17.1% from the left peak ₹138,990.00 (2026-07-07) to the low ₹115,190.00 (2026-10-29) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 17.1% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 17.1% against the Nifty 500's 10.0% over the same weeks: 1.7x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 4 of the cup's 18 weekly closes (22.2%) in its lower third (≤ ₹123,123.33) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 5.1 months, 2026-07-07 to 2026-12-08 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 6 sessions (1.2 weeks) from 2026-12-01 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹128,300.00 on 2026-12-08, 0.5% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 79.5% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹128,300.00 against the base's midpoint ₹127,090.00 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹128,300.00 against the 10-week average ₹125,042.50 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 4.2% from the pivot ₹133,960.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹133,960.00 is 3.6% below the left peak ₹138,990.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 17.1% down from the top, 3.7 months from the start (2026-07-07) to the low (2026-10-29) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 21.4 weeks, 2026-07-07 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 95 (first third = 100); -8.1% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 18.4% over 51 weeks (2025-12-19 → 2026-12-08) and has improved for 0 weeks since; still 18.4% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +4.6%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -0.8% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-08-31 | Flat base forming for 68 sessions; pivot ₹135,800.00 is 5.7% above the last close ₹128,520.00 | no | clear uptrend, prior uptrend, flat depth, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-07-07 | Second base forming for 107 sessions; pivot ₹138,990.00 is 8.1% above the last close ₹128,520.00 | no | clear uptrend, on top, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-04-16 | Breakout on 2026-07-03 over the pivot ₹132,885.00 on volume +111.9% vs normal; last close ₹128,520.00, -3.3% from the pivot | no | clear uptrend, vs market, base length, upper half, above 10wk, rs recovery, rs outperform |
| Double bottom | 2026-04-16 | Breakout on 2026-07-03 over the pivot ₹132,885.00 on volume +111.9% vs normal; last close ₹128,520.00, -3.3% from the pivot | no | clear uptrend, depth, vs market, base length, upper half, above 10wk, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
