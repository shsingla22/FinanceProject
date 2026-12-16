# VMART — V-Mart Retail Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 10 sessions; pivot ₹828.00 is 2.3% above the last close ₹809.75.** Does not qualify — fails second length, market new lows, consolidation, rs recovery.

![weekly chart with the general market](../charts/VMART.png)

**The market around it.** It ranks 762 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +8.7%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2013-02-20 (13.8 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.03x the average day of the 10 weeks before them — about the same — week by week 1.35x → 0.59x → 1.35x (mixed), while the price went +4.6%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (75,790 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 102,560 | 1.35x | +4.7% |
| 2026-12-11 | 5 | 44,598 | 0.59x | -3.6% |
| 2026-12-15 (in progress) | 2 | 102,184 | 1.35x | +3.6% |
| **The 3 weeks** | 12 | 78,346 | **1.03x** | **+4.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹809.75 | ₹868.90 | ₹457.90 | 6.8% | ₹777.20 | ₹774.82 | 73,783 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-12-02 | ₹816.10 |
| top +2% | 2026-12-02 | ₹821.50 |
| 2nd base low | 2026-12-11 | ₹771.10 |
| Pivot | 2026-12-03 | ₹828.00 |
| Last close | 2026-12-15 | ₹809.75 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-10-09): the left peak is 4.5% under the year's high ₹888.00 (2025-10-14); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-10-09): up 85.1% from ₹457.90 (2026-03-30) to ₹847.70 (2026-10-09) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 4.6%; the stock's usual weekly range 7.7%); ranges 7.0%, 5.5%, 5.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 65.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-12-02 over ₹805.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +2.0% over that pivot, to ₹821.50 on 2026-12-02 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹771.10 is 4.2% under the first base's pivot ₹805.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 10 sessions (2.0 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 6.1% down from the top, 0.3 months from the start (2026-12-02) to the low (2026-12-11) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.0 weeks, 2026-12-02 to 2026-12-15 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-12-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 99 (first third = 100); -0.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 16.0% over 6 weeks (2026-10-09 → 2026-11-20) and has improved for 4 weeks since; still 11.0% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +10.6%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +3.9% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-10-09 | Breakout on 2026-12-02 over the pivot ₹805.00 on volume +92.7% vs normal; last close ₹809.75, +0.6% from the pivot | no | vs market, rounded, base length, shakeout, upper half, above 10wk, rs in base, rs recovery |
| Saucer with handle | 2025-11-13 | Breakout on 2026-08-21 over the pivot ₹824.45 on volume +265.5% vs normal; last close ₹809.75, -1.8% from the pivot | no | clear uptrend, saucer shallow, rounded, vs market, handle length, above 10wk, no wedge, handle drop |
| Base on top of base | 2026-06-19 | Breakout on 2026-08-21 over the pivot ₹824.45 on volume +265.5% vs normal; last close ₹809.75, -1.8% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Base on top of base | 2026-05-08 | Breakout on 2026-06-12 over the pivot ₹708.65 on volume -93.9% vs normal; last close ₹809.75, +14.3% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows, breakout volume, rs recovery, rs outperform |
| Cup with handle | 2026-02-11 | Breakout on 2026-05-07 over the pivot ₹661.00 on volume -69.3% vs normal; last close ₹809.75, +22.5% from the pivot | no | clear uptrend, prior uptrend, shakeout, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
