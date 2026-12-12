# ASHOKLEY — Ashok Leyland Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 20 sessions; pivot ₹178.83 is 17.8% above the last close ₹151.79.** Does not qualify — fails clear uptrend, rounded, upper half, above 10wk, handle drop, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/ASHOKLEY.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -5.1%, Nifty 500 +2.0%, Nifty Midcap 150 +2.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-05-25 (31.5 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.44x the average day of the 10 weeks before them — heavier — week by week 1.28x → 1.67x → 1.21x (mixed), while the price went -7.1%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (18,478,399 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 23,602,900 | 1.28x | -7.3% |
| 2026-12-04 | 5 | 30,892,676 | 1.67x | -1.9% |
| 2026-12-08 (in progress) | 2 | 22,351,480 | 1.21x | +2.2% |
| **The 3 weeks** | 11 | 26,688,904 | **1.44x** | **-7.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹151.79 | ₹215.42 | ₹138.03 | 29.5% | ₹154.60 | ₹159.07 | 21,468,157 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹182.70 | 2026-08-13 | ₹182.70 |
| cup low −23% ₹140.01 | 2026-10-26 | ₹140.01 |
| Pivot | 2026-11-09 | ₹178.83 |
| Last close | 2026-12-08 | ₹151.79 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 15.2% under the year's high ₹215.42 (2026-02-11) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 58.9% from ₹114.96 (2025-08-11) to ₹182.70 (2026-08-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.1%; the stock's usual weekly range 6.8%); ranges 18.4%, 5.8%, 10.2%, 10.4%, 5.5%, 3.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 59.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 2 such down week(s) (2026-11-20, 2026-12-04) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 23.4% from the left peak ₹182.70 (2026-08-13) to the low ₹140.01 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 23.4% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 23.4% against the Nifty 500's 9.4% over the same weeks: 2.5x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 5 of the cup's 13 weekly closes (38.5%) in its lower third (≤ ₹154.24) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 3.8 months, 2026-08-13 to 2026-12-08 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 20 sessions (4.0 weeks) from 2026-11-09 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹146.20 on 2026-12-04, 15.1% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 89.9% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹146.20 against the base's midpoint ₹161.35 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹146.20 against the 10-week average ₹154.47 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 18.2% from the pivot ₹178.83 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹178.83 is 2.1% below the left peak ₹182.70 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 23.4% down from the top, 2.4 months from the start (2026-08-13) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 16.0 weeks, 2026-08-13 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-11-20); 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-01), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 93 then 92 (first third = 100); -14.1% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 32.3% over 40 weeks (2026-02-27 → 2026-12-04) and has improved for 1 weeks since; still 31.4% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +7.6%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -5.5% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-09 | Flat base forming for 20 sessions; pivot ₹178.83 is 17.8% above the last close ₹151.79 | no | clear uptrend, prior uptrend, flat length, flat depth, sideways, consolidation, rs recovery, rs outperform |
| Flat base | 2026-07-03 | Breakout on 2026-08-03 over the pivot ₹167.55 on volume +81.4% vs normal; last close ₹151.79, -9.4% from the pivot | no | clear uptrend, flat length, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
