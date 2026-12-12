# PCJEWELLER — PC Jeweller Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 35 sessions; pivot ₹20.10 is 27.5% above the last close ₹15.76.** Does not qualify — fails short advance, on top, market new lows, rs recovery.

![weekly chart with the general market](../charts/PCJEWELLER.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +58.2%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2012-12-27 (13.9 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"). It made its 52-week low ₹7.47 on 2026-03-30, with the Nifty 500 in a correction, and is +111.0% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.56x the average day of the 10 weeks before them — lighter — week by week 0.41x → 0.49x → 1.06x (rising), while the price went +12.2%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (595,052,992 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 245,274,730 | 0.41x | +0.9% |
| 2026-12-04 | 5 | 290,419,949 | 0.49x | +7.0% |
| 2026-12-08 (in progress) | 2 | 630,623,108 | 1.06x | +4.0% |
| **The 3 weeks** | 11 | 335,858,626 | **0.56x** | **+12.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹15.76 | ₹20.10 | ₹7.47 | 21.6% | ₹15.51 | ₹12.10 | 555,299,487 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-10-16 | ₹16.28 |
| top +20% | 2026-10-19 | ₹18.65 |
| 2nd base low | 2026-12-02 | ₹13.82 |
| Pivot | 2026-10-22 | ₹20.10 |
| Last close | 2026-12-08 | ₹15.76 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-09-23): the left peak is 3.4% under the year's high ₹15.38 (2025-09-17); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-09-23): up 98.9% from ₹7.47 (2026-03-30) to ₹14.86 (2026-09-23) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 5.2%; the stock's usual weekly range 8.7%); ranges 10.8%, 8.6%, 12.3%, 4.4%, 10.4%, 7.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 39.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-16, 2026-10-23); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-10-16 over ₹15.50 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +20.3% over that pivot, to ₹18.65 on 2026-10-19 | ❌ **fail** |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹13.82 is 10.8% under the first base's pivot ₹15.50 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 35 sessions (7.0 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 1 new three-month low(s) during the second base (the last on 2026-10-23) | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 25.9% down from the top, 1.4 months from the start (2026-10-19) to the low (2026-12-02) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 7.0 weeks, 2026-10-19 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-08), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 82 then 86 (first third = 100); -22.9% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 30.7% over 4 weeks (2026-10-23 → 2026-11-20) and has improved for 3 weeks since; still 22.9% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +78.1%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -8.2% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-09-23 | Breakout on 2026-10-16 over the pivot ₹15.50 on volume +328.3% vs normal; last close ₹15.76, +1.7% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, on top, second length, consolidation |
| Saucer with handle | 2025-09-17 | Breakout on 2026-09-23 over the pivot ₹14.44 on volume +122.2% vs normal; last close ₹15.76, +9.1% from the pivot | no | clear uptrend, saucer shallow, vs market, handle drop, wide loose |
| Base on top of base | 2026-09-07 | Breakout on 2026-09-23 over the pivot ₹14.44 on volume +122.2% vs normal; last close ₹15.76, +9.1% from the pivot | no | clear uptrend, short advance, second length, consolidation |
| Cup with handle | 2026-07-03 | Breakout on 2026-08-24 over the pivot ₹10.95 on volume +175.2% vs normal; last close ₹15.76, +43.9% from the pivot | no | clear uptrend, vs market, rounded, base length, handle length, upper half, above 10wk, handle drop, heavy selling, rs recovery |
| Double bottom | 2026-07-03 | Breakout on 2026-08-24 over the pivot ₹10.57 on volume +175.2% vs normal; last close ₹15.76, +49.1% from the pivot | no | clear uptrend, vs market, base length, upper half, heavy selling, rs recovery |
| Flat base | 2026-05-29 | Breakout on 2026-08-24 over the pivot ₹11.00 on volume +175.2% vs normal; last close ₹15.76, +43.3% from the pivot | no | clear uptrend, flat depth, heavy selling, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
