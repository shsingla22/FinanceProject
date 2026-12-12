# LLOYDSENGG — Lloyds Engineering Works Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 6 sessions; pivot ₹84.98 is 6.4% above the last close ₹79.84.** Does not qualify — fails clear uptrend, vs market, rounded, base length, upper half, above 10wk, consolidation, rs in base, rs recovery.

![weekly chart with the general market](../charts/LLOYDSENGG.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +51.7%, Nifty 500 +1.6%, Nifty Smallcap 250 +9.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2016-07-18 (10.4 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.44x the average day of the 10 weeks before them — lighter — week by week 0.49x → 0.41x → 0.42x (mixed), while the price went -4.6%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (11,964,800 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 5,815,644 | 0.49x | -5.3% |
| 2026-12-04 | 5 | 4,944,941 | 0.41x | +5.3% |
| 2026-12-11 | 5 | 4,979,632 | 0.42x | -4.3% |
| **The 3 weeks** | 14 | 5,206,103 | **0.44x** | **-4.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹79.84 | ₹104.20 | ₹37.40 | 23.4% | ₹85.87 | ₹85.69 | 8,902,905 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹91.71 | 2026-11-13 | ₹91.71 |
| cup low −15% ₹77.81 | 2026-11-27 | ₹77.81 |
| Pivot | 2026-12-04 | ₹84.98 |
| Last close | 2026-12-11 | ₹79.84 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 12.0% under the year's high ₹104.20 (2026-09-30) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 145.2% from ₹37.40 (2026-03-30) to ₹91.71 (2026-11-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 5.5%; the stock's usual weekly range 9.1%); ranges 6.6%, 7.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 86.0% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 15.2% from the left peak ₹91.71 (2026-11-13) to the low ₹77.81 (2026-11-27) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 15.2% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 15.2% against the Nifty 500's 1.4% over the same weeks: 10.7x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 1 of the cup's 4 weekly closes (25.0%) in its lower third (≤ ₹82.44) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.9 months, 2026-11-13 to 2026-12-11 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 6 sessions (1.2 weeks) from 2026-12-04 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹78.72 on 2026-12-11, 1.6% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 28.3% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹78.72 against the base's midpoint ₹84.76 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹78.72 against the 10-week average ₹85.87 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 7.4% from the pivot ₹84.98 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹84.98 is 7.3% below the left peak ₹91.71 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 15.2% down from the top, 0.5 months from the start (2026-11-13) to the low (2026-11-27) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.0 weeks, 2026-11-13 to 2026-12-11 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 91 (first third = 100); -12.4% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 26.7% over 10 weeks (2026-10-01 → 2026-12-11) and has improved for 0 weeks since; still 26.7% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock +19.6%, the Nifty 500 +9.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -13.2% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-30 | Right side of the W forming for 50 sessions; pivot ₹91.71 is 14.9% above the last close ₹79.84 | no | vs market, base length, rs in base, rs recovery |
| Double bottom | 2026-11-13 | Right side of the W forming for 20 sessions; pivot ₹84.98 is 6.4% above the last close ₹79.84 | no | clear uptrend, vs market, base length, second bottom, consolidation, rs in base, rs recovery |
| Flat base | 2026-11-13 | Flat base forming for 20 sessions; pivot ₹91.71 is 14.9% above the last close ₹79.84 | no | clear uptrend, flat length, flat depth, consolidation, rs in base, rs recovery |
| Flat base | 2026-07-13 | Breakout on 2026-08-07 over the pivot ₹95.10 on volume +245.0% vs normal; last close ₹79.84, -16.0% from the pivot — since fallen below the base's last low | no | flat length, consolidation, rs in base |
| High tight flag | 2026-05-27 | Breakout on 2026-06-16 over the pivot ₹79.40 on volume +886.0% vs normal; last close ₹79.84, +0.6% from the pivot | no | clear uptrend, rs in base, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
