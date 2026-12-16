# MILKYMIST — MILKY MIST DAIRY FOOD L

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 14 sessions; pivot ₹372.00 is 20.5% above the last close ₹308.60.** Does not qualify — fails second length, market new lows, consolidation.

![weekly chart with the general market](../charts/MILKYMIST.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 317). Its size segment is the Nifty Smallcap 250. Over the last year: the stock +70.0%, Nifty 500 +3.1%, Nifty Smallcap 250 -1.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2026-08-18 (0.3 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.03x the average day of the 10 weeks before them — about the same — week by week 0.64x → 1.44x → 0.97x (mixed), while the price went -14.2%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,816,143 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 1,156,888 | 0.64x | -3.6% |
| 2026-12-11 | 5 | 2,621,341 | 1.44x | -12.4% |
| 2026-12-15 (in progress) | 2 | 1,758,754 | 0.97x | +1.6% |
| **The 3 weeks** | 12 | 1,867,388 | **1.03x** | **-14.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹308.60 | ₹372.00 | ₹165.00 | 17.0% | ₹312.55 | — | 1,326,215 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-20 | ₹323.65 |
| top +13% | 2026-11-26 | ₹360.00 |
| 2nd base low | 2026-12-14 | ₹292.20 |
| Pivot | 2026-12-01 | ₹372.00 |
| Last close | 2026-12-15 | ₹308.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-10-08): only 35 sessions of history before the left peak | — n/a |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-10-08): only 35 sessions of history before the left peak | — n/a |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 4 (range ≤ 9.0%; the stock's usual weekly range 14.9%); ranges 13.9%, 7.3%, 11.7%, 7.1% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 42.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-12-11) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-11-20 over ₹319.70 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +12.6% over that pivot, to ₹360.00 on 2026-11-26 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹292.20 is 8.6% under the first base's pivot ₹319.70 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 14 sessions (2.8 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 18.8% down from the top, 0.6 months from the start (2026-11-26) to the low (2026-12-14) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.8 weeks, 2026-11-26 to 2026-12-15 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-12-11); 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-12-11), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 85 then 87 (first third = 100); -15.1% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | under six months of RS history | — n/a |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | under six months of history | — n/a |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -0.1% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| High tight flag | 2026-10-08 | Breakout on 2026-11-25 over the pivot ₹342.40 on volume +39.6% vs normal; last close ₹308.60, -9.9% from the pivot | no | breakout volume |
| Cup with handle | 2026-10-08 | Breakout on 2026-11-20 over the pivot ₹319.70 on volume -66.8% vs normal; last close ₹308.60, -3.5% from the pivot | no | vs market, rounded, base length, upper half, above 10wk, no wedge, breakout volume, consolidation, rs in base |
| Flat base | 2026-10-30 | Breakout on 2026-11-20 over the pivot ₹319.70 on volume -66.8% vs normal; last close ₹308.60, -3.5% from the pivot | no | flat length, breakout volume, consolidation |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
