# MAXESTATES — MAX ESTATES LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-09-18 over the pivot ₹584.00 on volume -3.1% vs normal; last close ₹622.90, +6.7% from the pivot.** Does not qualify — fails flat length, flat depth, breakout volume, consolidation.

**§11:** +6.7% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/MAXESTATES.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 590). Its size segment is the Nifty Microcap 250. Over the last year: the stock +31.4%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2023-10-30 (3.1 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"). It made its 52-week low ₹305.45 on 2026-03-30, with the Nifty 500 in a correction, and is +103.9% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.72x the average day of the 10 weeks before them — heavier — week by week 2.87x → 0.92x → 1.44x (mixed), while the price went +3.3%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (124,749 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 357,775 | 2.87x | +0.9% |
| 2026-12-04 | 5 | 114,994 | 0.92x | -0.4% |
| 2026-12-08 (in progress) | 2 | 179,362 | 1.44x | +2.9% |
| **The 3 weeks** | 11 | 214,981 | **1.72x** | **+3.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹622.90 | ₹652.80 | ₹305.45 | 4.6% | ₹556.79 | ₹500.54 | 110,505 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −17% | 2026-09-02 | ₹485.10 |
| base high ₹584.00 | 2026-09-17 | ₹584.00 |
| Pivot | 2026-09-17 | ₹584.00 |
| Breakout | 2026-09-18 | ₹594.00 |
| Last close | 2026-12-08 | ₹622.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 89.6% from ₹305.45 (2026-03-30) to ₹579.00 (2026-08-26) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 4.7%; the stock's usual weekly range 7.9%); ranges 15.5%, 14.0%, 6.9%, 8.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-04) traded 101.4% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 16 sessions (3.2 weeks) from 2026-08-26 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 16.9% from the base's high ₹584.00 to its low ₹485.10 (2026-09-02) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 16.9% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +7.2% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +37.9% from the cup with handle pivot ₹420.00 (breakout 2026-05-22) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | -3.1% against the 50-day average on 2026-09-18 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹594.00, +1.7% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 16.2% down from the top, 0.2 months from the start (2026-08-26) to the low (2026-09-02) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.2 weeks, 2026-08-26 to 2026-09-17 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-08-28), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 106 then 110 (first third = 100); +11.3% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-09-17) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-09-17: the stock +56.7%, the Nifty 500 +5.9% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +52.2% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-05-26 | Breakout on 2026-06-17 over the pivot ₹460.20 on volume -5.4% vs normal; last close ₹622.90, +35.4% from the pivot | no | clear uptrend, second length, market new lows, breakout volume, consolidation, rs recovery |
| Cup with handle | 2026-02-10 | Breakout on 2026-05-22 over the pivot ₹420.00 on volume +82.5% vs normal; last close ₹622.90, +48.3% from the pivot | no | clear uptrend, vs market, rounded, upper half, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
