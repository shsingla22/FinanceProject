# ERIS — Eris Lifesciences Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 17 sessions; pivot ₹1,381.10 is 11.1% above the last close ₹1,243.60.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, upper half, heavy selling, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/ERIS.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -19.9%, Nifty 500 +1.6%, Nifty Smallcap 250 +9.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2017-06-29 (9.5 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.57x the average day of the 10 weeks before them — lighter — week by week 0.25x → 0.34x → 1.05x (rising), while the price went -5.6%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (155,779 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 39,624 | 0.25x | -1.2% |
| 2026-12-04 | 5 | 53,115 | 0.34x | -1.7% |
| 2026-12-11 | 5 | 164,166 | 1.05x | -2.8% |
| **The 3 weeks** | 14 | 88,921 | **0.57x** | **-5.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,243.60 | ₹1,740.00 | ₹1,069.00 | 28.5% | ₹1,226.76 | ₹1,319.72 | 142,509 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,499.00 | 2026-07-16 | ₹1,499.00 |
| cup low −29% ₹1,069.00 | 2026-10-26 | ₹1,069.00 |
| Pivot | 2026-11-18 | ₹1,381.10 |
| Last close | 2026-12-11 | ₹1,243.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 20.5% under the year's high ₹1,885.00 (2025-07-30) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 24.9% from ₹1,200.00 (2026-04-28) to ₹1,499.00 (2026-07-16) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 3.4%; the stock's usual weekly range 5.7%); ranges 7.6%, 6.1%, 3.4%, 4.9%, 7.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 61.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 28.7% from the left peak ₹1,499.00 (2026-07-16) to the low ₹1,069.00 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 28.7% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 28.7% against the Nifty 500's 10.0% over the same weeks: 2.9x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 5 of the cup's 18 weekly closes (27.8%) in its lower third (≤ ₹1,212.33) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.9 months, 2026-07-16 to 2026-12-11 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-18 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,236.50 on 2026-12-11, 5.2% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 26.2% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,236.50 against the base's midpoint ₹1,284.00 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,236.50 against the 10-week average ₹1,226.76 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 10.5% from the pivot ₹1,381.10 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,381.10 is 7.9% below the left peak ₹1,499.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 28.7% down from the top, 3.4 months from the start (2026-07-16) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 20.6 weeks, 2026-07-16 to 2026-12-11 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 2 down week(s) on 2x+ the 10-week average volume (2026-08-14, 2026-10-01); 1 up week(s) on such volume | ❌ **fail** |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-01), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 92 (first third = 100); -17.7% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 23.0% over 44 weeks (2025-12-19 → 2026-10-23) and has improved for 7 weeks since; still 22.7% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock -8.9%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -2.8% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-18 | Right side of the W forming for 17 sessions; pivot ₹1,332.50 is 7.1% above the last close ₹1,243.60 | no | clear uptrend, prior uptrend, depth, vs market, base length, consolidation, rs in base, rs recovery, rs outperform |
| Flat base | 2026-11-18 | Flat base forming for 17 sessions; pivot ₹1,381.10 is 11.1% above the last close ₹1,243.60 | no | clear uptrend, prior uptrend, flat length, consolidation, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-05-21 | Breakout on 2026-07-16 over the pivot ₹1,488.00 on volume +27.0% vs normal; last close ₹1,243.60, -16.4% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, rounded, base length, shakeout, upper half, breakout volume, rs recovery, rs outperform |
| Cup with handle | 2026-04-16 | Breakout on 2026-05-20 over the pivot ₹1,419.50 on volume +1399.9% vs normal; last close ₹1,243.60, -12.4% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-02-12 | Breakout on 2026-05-20 over the pivot ₹1,419.50 on volume +1399.9% vs normal; last close ₹1,243.60, -12.4% from the pivot — since fallen below the base's last low | no | clear uptrend, shakeout, upper half, above 10wk, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
