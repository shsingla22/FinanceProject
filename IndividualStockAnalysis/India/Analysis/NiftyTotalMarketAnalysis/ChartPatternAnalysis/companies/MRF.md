# MRF — MRF Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 11 sessions; pivot ₹133,960.00 is 2.0% above the last close ₹131,280.00.** Does not qualify — fails clear uptrend, prior uptrend, rounded, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/MRF.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -13.8%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1996-09-18 (30.2 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.44x the average day of the 10 weeks before them — heavier — week by week 2.40x → 0.71x → 0.91x (mixed), while the price went +2.6%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (3,714 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 8,896 | 2.40x | +0.6% |
| 2026-12-11 | 5 | 2,629 | 0.71x | +0.6% |
| 2026-12-15 (in progress) | 2 | 3,378 | 0.91x | +1.3% |
| **The 3 weeks** | 12 | 5,365 | **1.44x** | **+2.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹131,280.00 | ₹155,385.00 | ₹115,190.00 | 15.5% | ₹126,063.00 | ₹128,024.50 | 4,256 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹138,990.00 | 2026-07-07 | ₹138,990.00 |
| cup low −17% ₹115,190.00 | 2026-10-29 | ₹115,190.00 |
| Pivot | 2026-12-01 | ₹133,960.00 |
| Last close | 2026-12-15 | ₹131,280.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 15.0% under the year's high ₹163,600.00 (2025-10-24) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 13.9% from ₹122,000.00 (2026-05-29) to ₹138,990.00 (2026-07-07) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 2.7%; the stock's usual weekly range 4.5%); ranges 4.2%, 2.8%, 3.0%, 4.4%, 2.1%, 1.6% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 57.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-13, 2026-12-04); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 17.1% from the left peak ₹138,990.00 (2026-07-07) to the low ₹115,190.00 (2026-10-29) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 17.1% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 17.1% against the Nifty 500's 10.0% over the same weeks: 1.7x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 4 of the cup's 18 weekly closes (22.2%) in its lower third (≤ ₹123,123.33) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 5.3 months, 2026-07-07 to 2026-12-15 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 11 sessions (2.2 weeks) from 2026-12-01 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹127,405.00 on 2026-12-11, 1.1% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 55.3% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹127,405.00 against the base's midpoint ₹127,090.00 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹127,405.00 against the 10-week average ₹125,144.00 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 4.9% from the pivot ₹133,960.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹133,960.00 is 3.6% below the left peak ₹138,990.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 17.1% down from the top, 3.7 months from the start (2026-07-07) to the low (2026-10-29) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 22.4 weeks, 2026-07-07 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 95 (first third = 100); -5.8% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 17.2% over 37 weeks (2026-02-13 → 2026-10-30) and has improved for 7 weeks since; still 15.7% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +2.1%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +0.6% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-08-31 | Flat base forming for 73 sessions; pivot ₹135,800.00 is 3.4% above the last close ₹131,280.00 | no | clear uptrend, prior uptrend, flat depth, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-07-07 | Second base forming for 112 sessions; pivot ₹138,990.00 is 5.9% above the last close ₹131,280.00 | no | clear uptrend, on top, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-04-16 | Breakout on 2026-07-03 over the pivot ₹132,885.00 on volume +111.9% vs normal; last close ₹131,280.00, -1.2% from the pivot | no | clear uptrend, vs market, base length, upper half, above 10wk, rs recovery, rs outperform |
| Double bottom | 2026-04-16 | Breakout on 2026-07-03 over the pivot ₹132,885.00 on volume +111.9% vs normal; last close ₹131,280.00, -1.2% from the pivot | no | clear uptrend, depth, vs market, base length, upper half, above 10wk, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
