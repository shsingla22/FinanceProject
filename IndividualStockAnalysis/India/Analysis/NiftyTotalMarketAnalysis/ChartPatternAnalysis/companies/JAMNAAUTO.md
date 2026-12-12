# JAMNAAUTO — Jamna Auto Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 16 sessions; pivot ₹156.00 is 27.6% above the last close ₹122.30.** Does not qualify — fails vs market, rounded, base length, upper half, above 10wk, handle drop, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/JAMNAAUTO.png)

**The market around it.** It ranks 796 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -0.1%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2010-12-10 (16.0 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.76x the average day of the 10 weeks before them — about the same — week by week 0.63x → 0.86x → 0.75x (mixed), while the price went -11.1%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (2,846,223 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 1,800,946 | 0.63x | -6.0% |
| 2026-12-04 | 5 | 2,447,245 | 0.86x | -1.9% |
| 2026-12-08 (in progress) | 2 | 2,141,786 | 0.75x | -3.6% |
| **The 3 weeks** | 11 | 2,156,689 | **0.76x** | **-11.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹122.30 | ₹156.00 | ₹109.22 | 21.6% | ₹132.93 | ₹130.35 | 2,525,763 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹154.00 | 2026-10-07 | ₹154.00 |
| cup low −22% ₹119.71 | 2026-10-26 | ₹119.71 |
| Pivot | 2026-11-16 | ₹156.00 |
| Last close | 2026-12-08 | ₹122.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 71.6% from ₹89.74 (2025-11-07) to ₹154.00 (2026-10-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 5.5%; the stock's usual weekly range 9.1%); ranges 13.4%, 14.3%, 15.6%, 8.9%, 7.2%, 4.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 40.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 22.3% from the left peak ₹154.00 (2026-10-07) to the low ₹119.71 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 22.3% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.3% against the Nifty 500's 3.8% over the same weeks: 5.9x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 5 weekly closes (40.0%) in its lower third (≤ ₹131.14) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.0 months, 2026-10-07 to 2026-12-08 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 16 sessions (3.2 weeks) from 2026-11-16 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹121.50 on 2026-12-04, 10.1% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 64.0% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹121.50 against the base's midpoint ₹136.85 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹121.50 against the 10-week average ₹133.87 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 22.1% from the pivot ₹156.00 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹156.00 is -1.3% ABOVE the left peak ₹154.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 22.3% down from the top, 0.6 months from the start (2026-10-07) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 8.6 weeks, 2026-10-07 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 87 (first third = 100); -22.8% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 22.8% over 9 weeks (2026-10-09 → 2026-12-08) and has improved for 0 weeks since; still 22.8% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +4.2%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -8.8% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Ascending base | 2026-09-15 | Ascending base forming for 58 sessions; pivot ₹156.00 is 27.6% above the last close ₹122.30 | no | three pullbacks, higher lows, market pullbacks, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-07-02 | Breakout on 2026-08-04 over the pivot ₹141.60 on volume +66.7% vs normal; last close ₹122.30, -13.6% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, market new lows, rs recovery |
| Cup with handle | 2026-05-08 | Breakout on 2026-07-02 over the pivot ₹135.99 on volume +139.4% vs normal; last close ₹122.30, -10.1% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, rs recovery |
| Double bottom | 2026-02-16 | Breakout on 2026-07-02 over the pivot ₹135.99 on volume +139.4% vs normal; last close ₹122.30, -10.1% from the pivot — since fallen below the base's last low | no | upper half, rs recovery |
| Flat base | 2026-05-29 | Breakout on 2026-07-02 over the pivot ₹135.99 on volume +139.4% vs normal; last close ₹122.30, -10.1% from the pivot | no | clear uptrend, flat length, flat depth, sideways, rs recovery |
| Ascending base | 2026-03-18 | Breakout on 2026-05-07 over the pivot ₹130.70 on volume +103.8% vs normal; last close ₹122.30, -6.4% from the pivot | no | clear uptrend, three pullbacks, higher lows, market pullbacks, rs in base, rs recovery |
| Base on top of base | 2025-12-11 | Breakout on 2026-01-02 over the pivot ₹129.99 on volume +287.8% vs normal; last close ₹122.30, -5.9% from the pivot — since fallen below the base's last low | no | clear uptrend, second length, market new lows, consolidation |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
