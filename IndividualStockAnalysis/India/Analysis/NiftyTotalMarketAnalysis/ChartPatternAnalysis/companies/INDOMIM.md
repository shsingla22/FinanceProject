# INDOMIM — INDO-MIM LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 12 sessions; pivot ₹1,478.00 is 1.9% above the last close ₹1,450.60.** Does not qualify — fails second length, market new lows, consolidation.

![weekly chart with the general market](../charts/INDOMIM.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 175). Its size segment is the Nifty Midcap 150. Over the last year: the stock +95.6%, Nifty 500 +3.6%, Nifty Midcap 150 -0.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2026-07-30 (0.4 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.56x the average day of the 10 weeks before them — lighter — week by week 0.73x → 0.47x → 0.35x (falling), while the price went +8.1%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,633,644 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 1,194,958 | 0.73x | +3.5% |
| 2026-12-11 | 5 | 761,012 | 0.47x | +3.6% |
| 2026-12-15 (in progress) | 2 | 568,913 | 0.35x | +0.8% |
| **The 3 weeks** | 12 | 909,806 | **0.56x** | **+8.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,450.60 | ₹1,478.00 | ₹700.00 | 1.8% | ₹1,285.17 | — | 1,236,813 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-27 | ₹1,342.40 |
| top +6% | 2026-11-30 | ₹1,405.00 |
| 2nd base low | 2026-12-02 | ₹1,328.10 |
| Pivot | 2026-12-14 | ₹1,478.00 |
| Last close | 2026-12-15 | ₹1,450.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-10-07): only 47 sessions of history before the left peak | — n/a |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-10-07): only 47 sessions of history before the left peak | — n/a |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 3 (range ≤ 7.0%; the stock's usual weekly range 11.6%); ranges 9.4%, 6.2%, 5.3% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-04) traded 164.2% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-11-27 over ₹1,322.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +6.3% over that pivot, to ₹1,405.00 on 2026-11-30 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,328.10 is 0.5% above the first base's pivot ₹1,322.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 12 sessions (2.4 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 5.5% down from the top, 0.1 months from the start (2026-11-30) to the low (2026-12-02) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.4 weeks, 2026-11-30 to 2026-12-15 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-12-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 103 then 104 (first third = 100); +3.8% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | under six months of RS history | — n/a |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | under six months of history | — n/a |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +13.7% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-10-07 | Breakout on 2026-11-27 over the pivot ₹1,322.00 on volume +27.3% vs normal; last close ₹1,450.60, +9.7% from the pivot | no | vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, handle drop, breakout volume, rs in base |
| Flat base | 2026-08-19 | Breakout on 2026-09-10 over the pivot ₹998.00; last close ₹1,450.60, +45.4% from the pivot | no | flat length, flat depth, consolidation |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
