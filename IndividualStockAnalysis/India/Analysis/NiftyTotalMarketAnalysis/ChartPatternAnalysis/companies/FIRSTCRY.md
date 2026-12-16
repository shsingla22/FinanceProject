# FIRSTCRY — Brainbees Solutions Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 9 sessions; pivot ₹177.43 is 10.3% above the last close ₹160.81.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk, consolidation, rs recovery, rs outperform.

![weekly chart with the general market](../charts/FIRSTCRY.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -44.6%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2024-08-13 (2.3 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.41x the average day of the 10 weeks before them — lighter — week by week 0.53x → 0.38x → 0.19x (falling), while the price went +0.4%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (7,349,650 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 3,864,042 | 0.53x | +7.8% |
| 2026-12-11 | 5 | 2,763,518 | 0.38x | -6.8% |
| 2026-12-15 (in progress) | 2 | 1,413,149 | 0.19x | -0.1% |
| **The 3 weeks** | 12 | 2,997,008 | **0.41x** | **+0.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹160.81 | ₹312.65 | ₹156.40 | 48.6% | ₹164.66 | ₹188.68 | 5,441,465 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹182.40 | 2026-11-18 | ₹182.40 |
| cup low −13% ₹158.60 | 2026-11-27 | ₹158.60 |
| Pivot | 2026-12-03 | ₹177.43 |
| Last close | 2026-12-15 | ₹160.81 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 47.2% under the year's high ₹345.45 (2025-11-13) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 16.6% from ₹156.40 (2026-10-30) to ₹182.40 (2026-11-18) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 4.9%; the stock's usual weekly range 8.2%); ranges 9.7%, 7.8%, 3.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 13.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 13.0% from the left peak ₹182.40 (2026-11-18) to the low ₹158.60 (2026-11-27) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 13.0% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 13.0% against the Nifty 500's 1.4% over the same weeks: 9.2x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 1 of the cup's 3 weekly closes (33.3%) in its lower third (≤ ₹166.53) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.9 months, 2026-11-18 to 2026-12-15 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 9 sessions (1.8 weeks) from 2026-12-03 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹159.51 on 2026-12-11, 2.6% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 23.0% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹159.51 against the base's midpoint ₹170.50 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹159.51 against the 10-week average ₹165.50 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 10.1% from the pivot ₹177.43 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹177.43 is 2.7% below the left peak ₹182.40 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 13.0% down from the top, 0.3 months from the start (2026-11-18) to the low (2026-11-27) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.8 weeks, 2026-11-18 to 2026-12-15 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 97 (first third = 100); -6.0% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 44.8% over 49 weeks (2026-01-02 → 2026-12-11) and has improved for 1 weeks since; still 44.7% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -26.5%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -3.7% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-14 | Right side of the W forming for 84 sessions; pivot ₹195.30 is 21.4% above the last close ₹160.81 | no | clear uptrend, prior uptrend, vs market, second bottom, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-09-28 | Right side of the W forming for 54 sessions; pivot ₹182.40 is 13.4% above the last close ₹160.81 | no | clear uptrend, prior uptrend, vs market, base length, second bottom, upper half, above 10wk, handle drop, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-11-18 | Right side of the W forming for 19 sessions; pivot ₹177.43 is 10.3% above the last close ₹160.81 | no | clear uptrend, prior uptrend, vs market, base length, consolidation, rs recovery, rs outperform |
| Flat base | 2026-09-28 | Flat base forming for 54 sessions; pivot ₹195.30 is 21.4% above the last close ₹160.81 | no | clear uptrend, prior uptrend, flat depth, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
