# KAJARIACER — Kajaria Ceramics Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 9 sessions; pivot ₹1,255.70 is 13.1% above the last close ₹1,109.80.** Does not qualify — fails rounded, upper half, above 10wk, handle drop, rs recovery, rs outperform.

![weekly chart with the general market](../charts/KAJARIACER.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +6.4%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2004-06-01 (22.5 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.52x the average day of the 10 weeks before them — lighter — week by week 0.73x → 0.40x → 0.33x (falling), while the price went -7.9%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (521,558 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 378,525 | 0.73x | +0.2% |
| 2026-12-11 | 5 | 208,068 | 0.40x | -6.8% |
| 2026-12-15 (in progress) | 2 | 171,474 | 0.33x | -1.3% |
| **The 3 weeks** | 12 | 272,993 | **0.52x** | **-7.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,109.80 | ₹1,275.00 | ₹869.60 | 13.0% | ₹1,172.08 | ₹1,185.72 | 396,280 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,275.00 | 2026-08-14 | ₹1,275.00 |
| cup low −15% ₹1,087.90 | 2026-10-29 | ₹1,087.90 |
| Pivot | 2026-12-03 | ₹1,255.70 |
| Last close | 2026-12-15 | ₹1,109.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 3.5% under the year's high ₹1,321.90 (2025-08-08); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 46.6% from ₹869.60 (2026-02-02) to ₹1,275.00 (2026-08-14) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.2%; the stock's usual weekly range 5.4%); ranges 3.6%, 5.4%, 6.1%, 5.4%, 8.7%, 3.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 44.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-10-30) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 14.7% from the left peak ₹1,275.00 (2026-08-14) to the low ₹1,087.90 (2026-10-29) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 14.7% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.7% against the Nifty 500's 9.2% over the same weeks: 1.6x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 13 weekly closes (15.4%) in its lower third (≤ ₹1,150.27) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.0 months, 2026-08-14 to 2026-12-15 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 9 sessions (1.8 weeks) from 2026-12-03 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,103.00 on 2026-12-15, 7.6% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 35.0% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,103.00 against the base's midpoint ₹1,181.45 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,103.00 against the 10-week average ₹1,172.08 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 12.2% from the pivot ₹1,255.70 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,255.70 is 1.5% below the left peak ₹1,275.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.7% down from the top, 2.5 months from the start (2026-08-14) to the low (2026-10-29) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 16.8 weeks, 2026-08-14 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | a head-and-shoulders bottom: shoulders 2026-09-29 ₹1,167.00 and 2026-11-18 ₹1,155.60, head 2026-10-29 ₹1,087.90 | ❌ **fail** |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 101 then 93 (first third = 100); -13.7% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 18.2% over 11 weeks (2026-10-01 → 2026-12-15) and has improved for 0 weeks since; still 18.2% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +0.3%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -11.3% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-14 | Right side of the W forming for 84 sessions; pivot ₹1,255.70 is 13.1% above the last close ₹1,109.80 | no | second bottom, rs recovery, rs outperform |
| Base on top of base | 2026-07-13 | Second base forming for 108 sessions; pivot ₹1,275.00 is 14.9% above the last close ₹1,109.80 | no | clear uptrend, on top, rs recovery, rs outperform |
| Flat base | 2026-11-09 | Breakout on 2026-12-03 over the pivot ₹1,245.90 on volume +43.0% vs normal; last close ₹1,109.80, -10.9% from the pivot — since fallen below the base's last low | no | flat length, consolidation |
| Cup with handle | 2026-04-28 | Breakout on 2026-07-13 over the pivot ₹1,232.90 on volume +124.4% vs normal; last close ₹1,109.80, -10.0% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, shakeout, rs recovery |
| Flat base | 2026-02-18 | Breakout on 2026-04-08 over the pivot ₹1,013.15 on volume +113.6% vs normal; last close ₹1,109.80, +9.5% from the pivot | no | clear uptrend, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
