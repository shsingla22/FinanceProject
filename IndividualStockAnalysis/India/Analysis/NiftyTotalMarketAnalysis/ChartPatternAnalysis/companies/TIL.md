# TIL — TIL LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 9 sessions; pivot ₹234.70 is 22.5% above the last close ₹191.52.** Does not qualify — fails clear uptrend, vs market, upper half, above 10wk, handle drop, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/TIL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,175). It ranks 1,175 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -27.7%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-09-27 (31.2 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.56x the average day of the 10 weeks before them — heavier — week by week 1.75x → 1.41x → 1.48x (mixed), while the price went -9.9%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (67,852 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 118,474 | 1.75x | +6.7% |
| 2026-12-11 | 5 | 95,359 | 1.41x | -11.6% |
| 2026-12-15 (in progress) | 2 | 100,148 | 1.48x | -4.4% |
| **The 3 weeks** | 12 | 105,788 | **1.56x** | **-9.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹191.52 | ₹300.20 | ₹161.25 | 36.2% | ₹207.85 | ₹220.70 | 75,423 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹261.94 | 2026-09-18 | ₹261.94 |
| cup low −28% ₹189.90 | 2026-11-26 | ₹189.90 |
| Pivot | 2026-12-03 | ₹234.70 |
| Last close | 2026-12-15 | ₹191.52 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 29.6% under the year's high ₹371.95 (2025-09-16) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 62.4% from ₹161.25 (2026-03-30) to ₹261.94 (2026-09-18) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 5.7%; the stock's usual weekly range 9.6%); ranges 7.8%, 17.9%, 6.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 66.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 27.5% from the left peak ₹261.94 (2026-09-18) to the low ₹189.90 (2026-11-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 27.5% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 27.5% against the Nifty 500's 6.6% over the same weeks: 4.2x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 6 of the cup's 12 weekly closes (50.0%) in its lower third (≤ ₹213.91) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.9 months, 2026-09-18 to 2026-12-15 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 9 sessions (1.8 weeks) from 2026-12-03 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹190.60 on 2026-12-15, 14.3% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 57.4% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹190.60 against the base's midpoint ₹225.92 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹190.60 against the 10-week average ₹207.85 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 18.8% from the pivot ₹234.70 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹234.70 is 10.4% below the left peak ₹261.94 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 27.5% down from the top, 2.3 months from the start (2026-09-18) to the low (2026-11-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 12.0 weeks, 2026-09-18 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 81 then 79 (first third = 100); -29.8% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 30.8% over 11 weeks (2026-10-01 → 2026-12-15) and has improved for 0 weeks since; still 30.8% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +5.3%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -8.9% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-18 | Right side of the W forming for 60 sessions; pivot ₹234.70 is 22.5% above the last close ₹191.52 | no | clear uptrend, vs market, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-07-30 | Breakout on 2026-09-18 over the pivot ₹255.30 on volume -87.3% vs normal; last close ₹191.52, -25.0% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume, rs recovery |
| Cup with handle | 2026-02-19 | Breakout on 2026-07-29 over the pivot ₹239.40 on volume +19535.4% vs normal; last close ₹191.52, -20.0% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, upper half, no wedge, handle drop, rs recovery |
| Base on top of base | 2026-06-19 | Breakout on 2026-07-29 over the pivot ₹239.40 on volume +19535.4% vs normal; last close ₹191.52, -20.0% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, market new lows, consolidation, rs recovery |
| Cup with handle | 2026-06-22 | Breakout on 2026-07-28 over the pivot ₹232.34 on volume +424.8% vs normal; last close ₹191.52, -17.6% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-06-22 | Breakout on 2026-07-28 over the pivot ₹232.34 on volume +424.8% vs normal; last close ₹191.52, -17.6% from the pivot | no | clear uptrend, vs market, base length, second bottom, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-04-15 | Breakout on 2026-06-18 over the pivot ₹205.00 on volume +330.7% vs normal; last close ₹191.52, -6.6% from the pivot | no | clear uptrend, vs market, base length, second bottom, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
