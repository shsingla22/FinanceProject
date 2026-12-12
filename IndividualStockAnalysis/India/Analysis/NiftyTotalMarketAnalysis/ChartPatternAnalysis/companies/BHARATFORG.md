# BHARATFORG — Bharat Forge Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-12-08 over the pivot ₹1,884.70 on volume +885.9% vs normal; last close ₹1,967.20, +4.4% from the pivot.** Does not qualify — fails clear uptrend, flat length, rs recovery, rs outperform.

**§11:** +4.4% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/BHARATFORG.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +38.4%, Nifty 500 +2.0%, Nifty Midcap 150 +2.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2003-04-04 (23.7 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.99x the average day of the 10 weeks before them — heavier — week by week 0.93x → 1.32x → 5.79x (rising), while the price went +12.4%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,185,094 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 1,107,005 | 0.93x | +1.2% |
| 2026-12-04 | 5 | 1,565,011 | 1.32x | +1.9% |
| 2026-12-08 (in progress) | 2 | 6,867,106 | 5.79x | +9.0% |
| **The 3 weeks** | 11 | 2,362,481 | **1.99x** | **+12.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,967.20 | ₹2,295.00 | ₹1,323.80 | 14.3% | ₹1,786.46 | ₹1,958.45 | 1,490,617 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹1,884.70 | 2026-11-05 | ₹1,884.70 |
| low −11% | 2026-11-06 | ₹1,680.10 |
| Pivot | 2026-11-05 | ₹1,884.70 |
| Breakout | 2026-12-08 | ₹1,967.20 |
| Last close | 2026-12-08 | ₹1,967.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 17.9% under the year's high ₹2,295.00 (2026-08-10) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 45.5% from ₹1,295.70 (2025-10-29) to ₹1,884.70 (2026-11-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.5%; the stock's usual weekly range 5.8%); ranges 11.8%, 4.7%, 5.0%, 4.6%, 4.6%, 12.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 51.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-12-08); 1 such down week(s) (2026-11-20) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 22 sessions (4.4 weeks) from 2026-11-05 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 10.9% from the base's high ₹1,884.70 to its low ₹1,680.10 (2026-11-06) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 10.9% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +5.4% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -5.2% from the cup with handle pivot ₹1,988.50 (breakout 2026-06-15) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +885.9% against the 50-day average on 2026-12-08 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,967.20, +4.4% over the pivot, in the lower half of the day's range | ❌ **fail** |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 10.9% down from the top, 0.0 months from the start (2026-11-05) to the low (2026-11-06) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.4 weeks, 2026-11-05 to 2026-12-07 — a square box (4–7 weeks, 10.9% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-08), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 102 (first third = 100); +2.7% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 24.0% over 15 weeks (2026-08-07 → 2026-11-20) and has improved for 3 weeks since; still 20.4% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-07: the stock -4.5%, the Nifty 500 +7.9% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -3.3% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-11-05 | Breakout on 2026-11-30 over the pivot ₹1,794.40 on volume +213.5% vs normal; last close ₹1,967.20, +9.6% from the pivot | no | clear uptrend, depth, vs market, rounded, base length, upper half, above 10wk, no wedge, consolidation, rs recovery, rs outperform |
| Base on top of base | 2026-06-29 | Breakout on 2026-08-07 over the pivot ₹2,238.00 on volume +1.6% vs normal; last close ₹1,967.20, -12.1% from the pivot — since fallen below the base's last low (the same base also meets the ascending base and flat base rules) | no | market new lows, breakout volume |
| Base on top of base | 2026-05-07 | Breakout on 2026-06-22 over the pivot ₹2,059.50 on volume +43.6% vs normal; last close ₹1,967.20, -4.5% from the pivot (the same base also meets the flat base rules) | no | market new lows |
| Cup with handle | 2026-05-08 | Breakout on 2026-06-15 over the pivot ₹1,988.50 on volume +41.7% vs normal; last close ₹1,967.20, -1.1% from the pivot | no | depth, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge |
| Double bottom | 2026-05-08 | Breakout on 2026-06-15 over the pivot ₹1,988.50 on volume +41.7% vs normal; last close ₹1,967.20, -1.1% from the pivot | no | depth, vs market, base length, second bottom |
| Base on top of base | 2026-02-26 | Breakout on 2026-05-07 over the pivot ₹1,949.90 on volume +389.5% vs normal; last close ₹1,967.20, +0.9% from the pivot (the same base also meets the base on top of base and flat base rules) | no | short advance |
| Double bottom | 2026-03-06 | Breakout on 2026-04-15 over the pivot ₹1,812.00 on volume +5.6% vs normal; last close ₹1,967.20, +8.6% from the pivot | no | base length, breakout volume, consolidation |
| Base on top of base | 2025-11-19 | Breakout on 2026-02-03 over the pivot ₹1,506.50 on volume +631.8% vs normal; last close ₹1,967.20, +30.6% from the pivot (the same base also meets the flat base rules) | no | clear uptrend |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
