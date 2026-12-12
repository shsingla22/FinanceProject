# AZAD — Azad Engineering Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 78 sessions; pivot ₹3,127.90 is 20.3% above the last close ₹2,600.10.** Does not qualify — fails rs in base, rs recovery.

It passes the pattern's own rules and the general rules, and fails only the rules of the document's sections 9–11 (wide and loose structures, faulty patterns, relative strength): rs in base, rs recovery.

![weekly chart with the general market](../charts/AZAD.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +57.1%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2023-12-28 (2.9 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.63x the average day of the 10 weeks before them — lighter — week by week 0.57x → 0.77x → 0.41x (mixed), while the price went +11.1%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (960,361 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 550,582 | 0.57x | +2.7% |
| 2026-12-04 | 5 | 734,890 | 0.77x | +8.2% |
| 2026-12-08 (in progress) | 2 | 398,385 | 0.41x | -0.1% |
| **The 3 weeks** | 11 | 606,686 | **0.63x** | **+11.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,600.10 | ₹3,127.90 | ₹1,360.00 | 16.9% | ₹2,548.19 | ₹2,486.73 | 968,432 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-08-10 | ₹2,549.70 |
| top +20% | 2026-08-17 | ₹2,986.60 |
| 2nd base low | 2026-11-25 | ₹2,254.10 |
| Pivot | 2026-09-30 | ₹3,127.90 |
| Last close | 2026-12-08 | ₹2,600.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-13): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-13): up 86.0% from ₹1,360.00 (2026-03-23) to ₹2,530.00 (2026-07-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 5.0%; the stock's usual weekly range 8.3%); ranges 11.0%, 5.6%, 8.7%, 7.4%, 8.6%, 2.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 55.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-14, 2026-08-21, 2026-10-01); 1 such down week(s) (2026-11-20) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-08-10 over ₹2,493.90 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +19.8% over that pivot, to ₹2,986.60 on 2026-08-17 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹2,254.10 is 9.6% under the first base's pivot ₹2,493.90 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 78 sessions (15.6 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 24.5% down from the top, 3.3 months from the start (2026-08-17) to the low (2026-11-25) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 15.6 weeks, 2026-08-17 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-11-20); 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-30), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 85 (first third = 100); -11.2% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 27.0% over 6 weeks (2026-10-09 → 2026-11-20) and has improved for 3 weeks since; still 19.6% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +19.5%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -4.1% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-07-13 | Breakout on 2026-08-10 over the pivot ₹2,493.90 on volume +120.2% vs normal; last close ₹2,600.10, +4.3% from the pivot | no | depth, vs market, base length |
| Base on top of base | 2026-07-09 | Breakout on 2026-08-10 over the pivot ₹2,530.00 on volume +120.2% vs normal; last close ₹2,600.10, +2.8% from the pivot (the same base also meets the flat base rules) | no | market new lows |
| Base on top of base | 2026-06-04 | Breakout on 2026-07-09 over the pivot ₹2,333.80 on volume +359.6% vs normal; last close ₹2,600.10, +11.4% from the pivot (the same base also meets the flat base rules) | no | market new lows |
| Double bottom | 2026-06-10 | Breakout on 2026-07-07 over the pivot ₹2,248.00 on volume +90.1% vs normal; last close ₹2,600.10, +15.7% from the pivot | no | vs market, base length, second bottom, consolidation |
| Cup with handle | 2026-05-08 | Breakout on 2026-06-04 over the pivot ₹2,145.90 on volume +67.1% vs normal; last close ₹2,600.10, +21.2% from the pivot | no | vs market, rounded, base length, upper half, above 10wk, consolidation |
| Double bottom | 2026-05-08 | Breakout on 2026-06-04 over the pivot ₹2,145.90 on volume +67.1% vs normal; last close ₹2,600.10, +21.2% from the pivot | no | vs market, base length, second bottom, consolidation |
| Double bottom | 2025-06-02 | Breakout on 2026-04-15 over the pivot ₹1,769.00 on volume +183.7% vs normal; last close ₹2,600.10, +47.0% from the pivot | no | vs market, base length, second bottom, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
