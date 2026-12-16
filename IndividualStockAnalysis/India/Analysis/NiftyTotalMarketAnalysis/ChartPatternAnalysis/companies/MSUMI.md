# MSUMI — Motherson Sumi Wiring India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 17 sessions; pivot ₹43.05 is 0.4% above the last close ₹42.86 (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery.

![weekly chart with the general market](../charts/MSUMI.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -4.2%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2022-03-28 (4.7 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"). It made its 52-week low ₹32.70 on 2026-10-05, with the Nifty 500 in a correction, and is +31.1% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.67x the average day of the 10 weeks before them — lighter — week by week 0.64x → 0.68x → 0.70x (rising), while the price went +2.1%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (15,161,111 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 9,702,727 | 0.64x | -3.9% |
| 2026-12-11 | 5 | 10,382,832 | 0.68x | +1.9% |
| 2026-12-15 (in progress) | 2 | 10,601,900 | 0.70x | +4.2% |
| **The 3 weeks** | 12 | 10,135,966 | **0.67x** | **+2.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹42.86 | ₹53.59 | ₹32.70 | 20.0% | ₹39.27 | ₹38.54 | 14,357,022 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-19 | ₹41.25 |
| top +7% | 2026-11-20 | ₹42.95 |
| 2nd base low | 2026-12-11 | ₹39.39 |
| Pivot | 2026-12-15 | ₹43.05 |
| Last close | 2026-12-15 | ₹42.86 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-03): the left peak is 21.2% under the year's high ₹53.59 (2026-01-06) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-03): up 18.3% from ₹35.70 (2026-03-23) to ₹42.22 (2026-08-03) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 3.7%; the stock's usual weekly range 6.2%); ranges 10.7%, 4.0%, 6.7%, 5.0%, 3.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-04) traded 101.2% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-11-19 over ₹40.25 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +6.7% over that pivot, to ₹42.95 on 2026-11-20 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹39.39 is 2.1% under the first base's pivot ₹40.25 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 17 sessions (3.4 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 8.3% down from the top, 0.7 months from the start (2026-11-20) to the low (2026-12-11) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.4 weeks, 2026-11-20 to 2026-12-15 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20, 2026-12-11), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 100 (first third = 100); -0.1% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 26.7% over 38 weeks (2026-01-02 → 2026-09-25) and has improved for 12 weeks since; still 14.4% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +13.2%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +5.5% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-08-03 | Breakout on 2026-11-19 over the pivot ₹40.25 on volume +143.6% vs normal; last close ₹42.86, +6.5% from the pivot | no | clear uptrend, prior uptrend, vs market, rs recovery, rs outperform |
| Double bottom | 2026-05-07 | Breakout on 2026-06-25 over the pivot ₹38.85 on volume +1958.9% vs normal; last close ₹42.86, +10.3% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, upper half, above 10wk, no wedge, rs in base, rs recovery, rs outperform |
| Base on top of base | 2025-09-09 | Breakout on 2026-01-05 over the pivot ₹50.54 on volume +303.2% vs normal; last close ₹42.86, -15.2% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, market new lows, three bottoms, rs in base |
| Cup with handle | 2025-11-20 | Breakout on 2025-12-19 over the pivot ₹46.74 on volume +1003.8% vs normal; last close ₹42.86, -8.3% from the pivot — since fallen below the base's last low | no | depth, vs market, rounded, base length, upper half, above 10wk, rs in base |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
