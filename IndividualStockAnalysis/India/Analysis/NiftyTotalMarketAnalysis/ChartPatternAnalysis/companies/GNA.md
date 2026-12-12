# GNA — GNA AXLES LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 6 sessions; pivot ₹561.00 is 6.4% above the last close ₹527.40.** Does not qualify — fails vs market, rounded, base length, upper half, above 10wk, consolidation, rs in base, rs recovery.

![weekly chart with the general market](../charts/GNA.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,071). It ranks 1,071 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +69.4%, Nifty 500 +1.6%, Nifty Microcap 250 +11.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2016-09-26 (10.2 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.24x the average day of the 10 weeks before them — lighter — week by week 0.21x → 0.36x → 0.14x (mixed), while the price went -0.9%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (624,783 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 133,532 | 0.21x | -1.9% |
| 2026-12-04 | 5 | 225,672 | 0.36x | +4.6% |
| 2026-12-11 | 5 | 87,949 | 0.14x | -3.4% |
| **The 3 weeks** | 14 | 150,160 | **0.24x** | **-0.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹527.40 | ₹648.00 | ₹295.00 | 18.6% | ₹542.01 | ₹511.82 | 296,757 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹604.15 | 2026-11-12 | ₹604.15 |
| cup low −16% ₹508.05 | 2026-11-30 | ₹508.05 |
| Pivot | 2026-12-04 | ₹561.00 |
| Last close | 2026-12-11 | ₹527.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 6.8% under the year's high ₹648.00 (2026-09-24); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 104.8% from ₹295.00 (2025-12-30) to ₹604.15 (2026-11-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 5.4%; the stock's usual weekly range 8.9%); ranges 9.7%, 5.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 66.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 15.9% from the left peak ₹604.15 (2026-11-12) to the low ₹508.05 (2026-11-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 15.9% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 15.9% against the Nifty 500's 1.4% over the same weeks: 11.2x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 4 weekly closes (50.0%) in its lower third (≤ ₹540.08) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.0 months, 2026-11-12 to 2026-12-11 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 6 sessions (1.2 weeks) from 2026-12-04 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹520.05 on 2026-12-11, 1.3% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 15.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹520.05 against the base's midpoint ₹556.10 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹520.05 against the 10-week average ₹542.01 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 7.3% from the pivot ₹561.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹561.00 is 7.1% below the left peak ₹604.15 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 15.9% down from the top, 0.6 months from the start (2026-11-12) to the low (2026-11-30) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.2 weeks, 2026-11-12 to 2026-12-11 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 93 (first third = 100); -11.1% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 20.3% over 11 weeks (2026-09-25 → 2026-12-11) and has improved for 0 weeks since; still 20.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock +48.9%, the Nifty 500 +9.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -10.9% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-24 | Right side of the W forming for 54 sessions; pivot ₹604.15 is 14.6% above the last close ₹527.40 | no | vs market, base length, second bottom, rs in base, rs recovery |
| Double bottom | 2026-11-12 | Right side of the W forming for 21 sessions; pivot ₹561.00 is 6.4% above the last close ₹527.40 | no | vs market, base length, second bottom, consolidation, rs in base, rs recovery |
| Flat base | 2026-10-28 | Flat base forming for 32 sessions; pivot ₹604.15 is 14.6% above the last close ₹527.40 | no | flat depth, rs recovery |
| Base on top of base | 2026-09-24 | Second base forming for 54 sessions; pivot ₹648.00 is 22.9% above the last close ₹527.40 | no | on top, rs in base, rs recovery |
| Base on top of base | 2026-07-16 | Breakout on 2026-09-24 over the pivot ₹601.65 on volume +1071.7% vs normal; last close ₹527.40, -12.3% from the pivot (the same base also meets the flat base rules) | no | short advance |
| Cup with handle | 2026-07-16 | Breakout on 2026-09-23 over the pivot ₹592.00 on volume +514.2% vs normal; last close ₹527.40, -10.9% from the pivot | no | vs market, rounded, base length, upper half, above 10wk, handle drop |
| Double bottom | 2026-08-18 | Breakout on 2026-09-21 over the pivot ₹564.00 on volume -48.8% vs normal; last close ₹527.40, -6.5% from the pivot | no | vs market, base length, breakout volume |
| Base on top of base | 2026-02-06 | Breakout on 2026-07-13 over the pivot ₹482.00 on volume +506.5% vs normal; last close ₹527.40, +9.4% from the pivot | no | clear uptrend, on top, heavy selling, three bottoms |
| Double bottom | 2026-02-09 | Breakout on 2026-07-02 over the pivot ₹467.00 on volume +127.0% vs normal; last close ₹527.40, +12.9% from the pivot | no | second bottom, heavy selling |
| Base on top of base | 2026-01-07 | Breakout on 2026-02-03 over the pivot ₹390.00 on volume +512.0% vs normal; last close ₹527.40, +35.2% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, second length, consolidation |
| Double bottom | 2025-09-24 | Breakout on 2026-01-05 over the pivot ₹331.00 on volume +1774.0% vs normal; last close ₹527.40, +59.3% from the pivot (2 other bases of the same kind, from 2025-07-24, 2025-08-20, broke out the same day) | no | clear uptrend, prior uptrend, depth, vs market, upper half, above 10wk, rs in base, rs recovery, rs outperform |
| Base on top of base | 2025-07-18 | Breakout on 2026-01-05 over the pivot ₹342.30 on volume +1774.0% vs normal; last close ₹527.40, +54.1% from the pivot | no | clear uptrend, prior uptrend, on top, market new lows, three bottoms, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
