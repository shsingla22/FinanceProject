# GIPCL — GUJ IND POW CO. LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 28 sessions; pivot ₹178.18 is 20.1% above the last close ₹148.31.** Does not qualify — fails clear uptrend, flat depth, sideways, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/GIPCL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,029). It ranks 1,029 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +2.7%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-02-08 (31.8 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.65x the average day of the 10 weeks before them — lighter — week by week 0.87x → 0.52x → 0.38x (falling), while the price went -1.5%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (320,366 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 280,215 | 0.87x | +2.2% |
| 2026-12-11 | 5 | 166,864 | 0.52x | -1.9% |
| 2026-12-15 (in progress) | 2 | 122,416 | 0.38x | -1.8% |
| **The 3 weeks** | 12 | 206,686 | **0.65x** | **-1.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹148.31 | ₹211.71 | ₹119.90 | 29.9% | ₹156.94 | ₹167.52 | 283,079 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹178.18 | 2026-11-05 | ₹178.18 |
| low −17% | 2026-12-15 | ₹147.00 |
| Pivot | 2026-11-05 | ₹178.18 |
| Last close | 2026-12-15 | ₹148.31 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 15.8% under the year's high ₹211.71 (2026-09-03) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 48.6% from ₹119.90 (2026-03-30) to ₹178.18 (2026-11-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 4.2%; the stock's usual weekly range 7.0%); ranges 4.6%, 6.1%, 4.7%, 6.3%, 2.7%, 3.0% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 21.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 28 sessions (5.6 weeks) from 2026-11-05 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 17.5% from the base's high ₹178.18 to its low ₹147.00 (2026-12-15) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 17.5% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -11.1% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +8.6% from the cup with handle pivot ₹164.00 (breakout 2026-08-10) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 17.5% down from the top, 1.3 months from the start (2026-11-05) to the low (2026-12-15) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 5.6 weeks, 2026-11-05 to 2026-12-15 — a flat base of 5+ weeks | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 91 (first third = 100); -12.4% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 30.5% over 15 weeks (2026-09-04 → 2026-12-15) and has improved for 0 weeks since; still 30.5% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -8.7%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -12.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-09-03 | Second base forming for 70 sessions; pivot ₹211.71 is 42.7% above the last close ₹148.31 | no | clear uptrend, short advance, on top, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-06-02 | Breakout on 2026-08-25 over the pivot ₹182.00 on volume +578.9% vs normal; last close ₹148.31, -18.5% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Ascending base | 2026-02-25 | Breakout on 2026-08-13 over the pivot ₹175.23 on volume +45.1% vs normal; last close ₹148.31, -15.4% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, market pullbacks |
| Base on top of base | 2026-07-13 | Breakout on 2026-08-12 over the pivot ₹172.80 on volume +2186.2% vs normal; last close ₹148.31, -14.2% from the pivot — since fallen below the base's last low | no | clear uptrend, market new lows |
| Cup with handle | 2026-07-13 | Breakout on 2026-08-10 over the pivot ₹164.00 on volume +94.2% vs normal; last close ₹148.31, -9.6% from the pivot — since fallen below the base's last low | no | clear uptrend, depth, vs market, rounded, base length, upper half, above 10wk, rs in base |
| Double bottom | 2026-07-13 | Breakout on 2026-08-10 over the pivot ₹164.00 on volume +94.2% vs normal; last close ₹148.31, -9.6% from the pivot | no | clear uptrend, depth, vs market, base length, second bottom, rs in base |
| Cup with handle | 2026-06-02 | Breakout on 2026-07-13 over the pivot ₹166.79 on volume +212.7% vs normal; last close ₹148.31, -11.1% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, no wedge, rs recovery |
| Double bottom | 2026-06-02 | Breakout on 2026-07-13 over the pivot ₹166.79 on volume +212.7% vs normal; last close ₹148.31, -11.1% from the pivot | no | clear uptrend, vs market, base length, second bottom, rs recovery |
| Flat base | 2026-04-29 | Breakout on 2026-05-29 over the pivot ₹162.99 on volume +418.8% vs normal; last close ₹148.31, -9.0% from the pivot | no | clear uptrend, flat length, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
