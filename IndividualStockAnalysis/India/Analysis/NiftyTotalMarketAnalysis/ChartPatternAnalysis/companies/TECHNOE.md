# TECHNOE — Techno Electric & Engineering Company Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 21 sessions; pivot ₹1,024.00 is 8.5% above the last close ₹943.40.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk, no wedge, handle drop, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/TECHNOE.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -14.1%, Nifty 500 +1.6%, Nifty Microcap 250 +11.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2018-12-04 (8.0 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 5.50x the average day of the 10 weeks before them — heavier — week by week 0.49x → 13.59x → 1.41x (mixed), while the price went +2.3%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (228,954 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 111,306 | 0.49x | -3.0% |
| 2026-12-04 | 5 | 3,112,265 | 13.59x | +9.2% |
| 2026-12-11 | 5 | 323,673 | 1.41x | -3.4% |
| **The 3 weeks** | 14 | 1,258,922 | **5.50x** | **+2.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹943.40 | ₹1,383.90 | ₹802.00 | 31.8% | ₹921.56 | ₹1,000.81 | 529,505 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,057.25 | 2026-09-21 | ₹1,057.25 |
| cup low −24% ₹802.00 | 2026-10-26 | ₹802.00 |
| Pivot | 2026-11-12 | ₹1,024.00 |
| Last close | 2026-12-11 | ₹943.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 29.0% under the year's high ₹1,488.10 (2025-09-15) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 21.5% from ₹870.00 (2026-01-27) to ₹1,057.25 (2026-09-21) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.5%; the stock's usual weekly range 7.5%); ranges 15.9%, 9.1%, 6.1%, 4.5%, 12.6%, 6.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 66.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30, 2026-11-08, 2026-12-04); 1 such down week(s) (2026-11-13) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 24.1% from the left peak ₹1,057.25 (2026-09-21) to the low ₹802.00 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 24.1% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 24.1% against the Nifty 500's 6.6% over the same weeks: 3.7x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 7 weekly closes (28.6%) in its lower third (≤ ₹887.08) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.7 months, 2026-09-21 to 2026-12-11 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 21 sessions (4.2 weeks) from 2026-11-12 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹890.00 on 2026-11-26, 5.8% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 41.8% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹890.00 against the base's midpoint ₹929.62 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹890.00 against the 10-week average ₹930.52 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 13.1% from the pivot ₹1,024.00 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,024.00 is 3.1% below the left peak ₹1,057.25 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 24.1% down from the top, 1.1 months from the start (2026-09-21) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 11.4 weeks, 2026-09-21 to 2026-12-11 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-11-13); 2 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 89 then 88 (first third = 100); -12.5% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 36.6% over 27 weeks (2026-05-22 → 2026-11-27) and has improved for 2 weeks since; still 33.9% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock -6.5%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +2.8% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-11-12 | Handle forming for 8 sessions; pivot ₹1,014.70 is 7.6% above the last close ₹943.40 | no | clear uptrend, prior uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-11-12 | Right side of the W forming for 21 sessions; pivot ₹1,014.70 is 7.6% above the last close ₹943.40 | no | clear uptrend, prior uptrend, vs market, base length, second bottom, rs in base, rs recovery, rs outperform |
| Flat base | 2026-11-12 | Flat base forming for 21 sessions; pivot ₹1,024.00 is 8.5% above the last close ₹943.40 | no | clear uptrend, prior uptrend, flat length, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-04-20 | Breakout on 2026-05-25 over the pivot ₹1,349.80 on volume +81.4% vs normal; last close ₹943.40, -30.1% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, market new lows, rs recovery |
| Flat base | 2026-02-26 | Breakout on 2026-04-17 over the pivot ₹1,227.65 on volume -3.1% vs normal; last close ₹943.40, -23.2% from the pivot — since fallen below the base's last low | no | clear uptrend, flat depth, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
