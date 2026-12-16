# POWERGRID — Power Grid Corporation of India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 11 sessions; pivot ₹283.00 is 7.4% above the last close ₹263.50.** Does not qualify — fails prior uptrend, rounded, upper half, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/POWERGRID.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -0.4%, Nifty 500 +2.9%, Nifty 100 +1.6%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2007-10-05 (19.2 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.32x the average day of the 10 weeks before them — heavier — week by week 1.65x → 1.06x → 1.12x (mixed), while the price went -1.8%: **heavier volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (10,624,678 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 17,578,689 | 1.65x | -2.5% |
| 2026-12-11 | 5 | 11,246,545 | 1.06x | +1.5% |
| 2026-12-15 (in progress) | 2 | 11,948,868 | 1.12x | -0.7% |
| **The 3 weeks** | 12 | 14,001,992 | **1.32x** | **-1.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹263.50 | ₹324.95 | ₹242.30 | 18.9% | ₹260.94 | ₹270.94 | 11,427,657 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹295.25 | 2026-06-24 | ₹295.25 |
| cup low −18% ₹242.30 | 2026-10-23 | ₹242.30 |
| Pivot | 2026-12-01 | ₹283.00 |
| Last close | 2026-12-15 | ₹263.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 9.1% under the year's high ₹324.95 (2026-04-27); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 18.1% from ₹250.00 (2026-02-02) to ₹295.25 (2026-06-24) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 2.3%; the stock's usual weekly range 3.8%); ranges 4.1%, 5.2%, 5.2%, 8.2%, 3.7%, 2.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 71.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 2 such down week(s) (2026-11-08, 2026-12-04) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 17.9% from the left peak ₹295.25 (2026-06-24) to the low ₹242.30 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 17.9% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 17.9% against the Nifty 500's 10.0% over the same weeks: 1.8x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 4 of the cup's 20 weekly closes (20.0%) in its lower third (≤ ₹259.95) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 5.7 months, 2026-06-24 to 2026-12-15 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 11 sessions (2.2 weeks) from 2026-12-01 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹261.10 on 2026-12-07, 1.3% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 91.5% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹261.10 against the base's midpoint ₹268.77 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹261.10 against the 10-week average ₹259.49 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 7.7% from the pivot ₹283.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹283.00 is 4.1% below the left peak ₹295.25 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 17.9% down from the top, 4.0 months from the start (2026-06-24) to the low (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 24.0 weeks, 2026-06-24 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-01), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | a head-and-shoulders bottom: shoulders 2026-08-19 ₹262.05 and 2026-11-06 ₹253.30, head 2026-10-23 ₹242.30 | ❌ **fail** |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 93 (first third = 100); -11.4% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 22.9% over 35 weeks (2026-03-13 → 2026-11-13) and has improved for 5 weeks since; still 22.6% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -7.8%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -2.1% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-30 | Second base forming for 12 sessions; pivot ₹283.00 is 7.4% above the last close ₹263.50 | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery, rs outperform |
| Flat base | 2026-11-02 | Breakout on 2026-11-30 over the pivot ₹272.95 on volume +157.0% vs normal; last close ₹263.50, -3.5% from the pivot | no | clear uptrend, prior uptrend, flat length, consolidation, rs recovery, rs outperform |
| Base on top of base | 2026-02-25 | Breakout on 2026-04-15 over the pivot ₹311.70 on volume +23.2% vs normal; last close ₹263.50, -15.5% from the pivot — since fallen below the base's last low (the same base also meets the ascending base and flat base rules) | no | clear uptrend, prior uptrend, breakout volume |
| Flat base | 2025-10-29 | Breakout on 2026-02-16 over the pivot ₹297.65 on volume +81.7% vs normal; last close ₹263.50, -11.5% from the pivot | no | clear uptrend, prior uptrend, flat depth, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
