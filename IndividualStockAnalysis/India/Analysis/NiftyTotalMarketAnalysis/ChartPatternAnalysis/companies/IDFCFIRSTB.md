# IDFCFIRSTB — IDFC First Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 13 sessions; pivot ₹88.99 is 8.3% above the last close ₹82.20.** Does not qualify — fails vs market, rounded, base length, rs outperform.

![weekly chart with the general market](../charts/IDFCFIRSTB.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +1.6%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2015-11-06 (11.1 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"). It made its 52-week low ₹58.08 on 2026-04-02, with the Nifty 500 in a correction, and is +41.5% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.10x the average day of the 10 weeks before them — about the same — week by week 1.47x → 0.97x → 0.51x (falling), while the price went -5.3%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (23,327,706 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 34,383,585 | 1.47x | -0.3% |
| 2026-12-11 | 5 | 22,577,671 | 0.97x | -3.1% |
| 2026-12-15 (in progress) | 2 | 11,848,488 | 0.51x | -1.9% |
| **The 3 weeks** | 12 | 25,708,605 | **1.10x** | **-5.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹82.20 | ₹89.61 | ₹58.08 | 8.3% | ₹80.56 | ₹81.12 | 22,641,203 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹89.61 | 2026-09-23 | ₹89.61 |
| cup low −22% ₹69.52 | 2026-10-26 | ₹69.52 |
| Pivot | 2026-11-27 | ₹88.99 |
| Last close | 2026-12-15 | ₹82.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 54.3% from ₹58.08 (2026-04-02) to ₹89.61 (2026-09-23) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 2.9%; the stock's usual weekly range 4.8%); ranges 7.1%, 9.2%, 4.4%, 5.5%, 5.1%, 3.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 57.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-12-04) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 22.4% from the left peak ₹89.61 (2026-09-23) to the low ₹69.52 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 22.4% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.4% against the Nifty 500's 6.6% over the same weeks: 3.4x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 8 weekly closes (25.0%) in its lower third (≤ ₹76.22) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.7 months, 2026-09-23 to 2026-12-15 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 13 sessions (2.6 weeks) from 2026-11-27 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹81.91 on 2026-12-15, 5.3% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 56.9% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹81.91 against the base's midpoint ₹79.56 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹81.91 against the 10-week average ₹80.56 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 8.0% from the pivot ₹88.99 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹88.99 is 0.7% below the left peak ₹89.61 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 22.4% down from the top, 1.1 months from the start (2026-09-23) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 11.4 weeks, 2026-09-23 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 98 (first third = 100); -8.4% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 9.9% under its 52-week high (2026-09-11) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +4.9%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +3.5% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-06-22 | Breakout on 2026-07-20 over the pivot ₹81.77 on volume +1.4% vs normal; last close ₹82.20, +0.5% from the pivot | no | second length, market new lows, breakout volume, consolidation, rs outperform |
| Cup with handle | 2026-01-02 | Breakout on 2026-06-22 over the pivot ₹79.09 on volume +74.2% vs normal; last close ₹82.20, +3.9% from the pivot | no | rounded, shakeout, no wedge, rs recovery, rs outperform |
| Base on top of base | 2025-10-31 | Breakout on 2025-12-15 over the pivot ₹82.82 on volume +70.2% vs normal; last close ₹82.20, -0.7% from the pivot (the same base also meets the flat base rules) | no | market new lows, three bottoms |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
