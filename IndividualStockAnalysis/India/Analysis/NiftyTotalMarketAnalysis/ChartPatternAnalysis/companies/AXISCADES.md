# AXISCADES — AXISCADES Technologies Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-08-31 over the pivot ₹1,645.00 on volume +43.1% vs normal; last close ₹1,803.50, +9.6% from the pivot.** Does not qualify — fails clear uptrend, flat length, consolidation, rs recovery.

**§11:** +9.6% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/AXISCADES.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +33.2%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2000-12-21 (26.0 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.87x the average day of the 10 weeks before them — about the same — week by week 1.16x → 0.57x → 0.87x (mixed), while the price went -5.0%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (220,927 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 255,893 | 1.16x | +0.0% |
| 2026-12-11 | 5 | 125,690 | 0.57x | -1.1% |
| 2026-12-15 (in progress) | 2 | 192,974 | 0.87x | -4.0% |
| **The 3 weeks** | 12 | 191,155 | **0.87x** | **-5.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,803.50 | ₹2,360.00 | ₹1,063.30 | 23.6% | ₹1,900.02 | ₹1,805.17 | 167,852 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −14% | 2026-08-14 | ₹1,416.10 |
| base high ₹1,645.00 | 2026-08-28 | ₹1,645.00 |
| Pivot | 2026-08-28 | ₹1,645.00 |
| Breakout | 2026-08-31 | ₹1,671.20 |
| Last close | 2026-12-15 | ₹1,803.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 25.6% under the year's high ₹2,211.00 (2026-05-11) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 54.6% from ₹1,063.30 (2026-01-22) to ₹1,644.00 (2026-08-04) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 6.2%; the stock's usual weekly range 10.3%); ranges 6.8%, 13.2%, 9.4%, 6.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-14) traded 124.4% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 19 sessions (3.8 weeks) from 2026-08-04 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 13.9% from the base's high ₹1,645.00 to its low ₹1,416.10 (2026-08-14) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 13.9% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +1.6% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +10.0% from the double bottom pivot ₹1,494.40 (breakout 2026-03-30) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +43.1% against the 50-day average on 2026-08-31 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,671.20, +1.6% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 13.9% down from the top, 0.3 months from the start (2026-08-04) to the low (2026-08-14) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.8 weeks, 2026-08-04 to 2026-08-28 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-08-14), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 104 then 104 (first third = 100); +0.5% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 33.1% over 14 weeks (2026-05-08 → 2026-08-14) and has improved for 2 weeks since; still 27.9% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-08-28: the stock +13.6%, the Nifty 500 +0.2% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +2.2% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-04-17 | Breakout on 2026-05-04 over the pivot ₹2,046.70 on volume +62.6% vs normal; last close ₹1,803.50, -11.9% from the pivot — since fallen below the base's last low | no | clear uptrend, short advance, second length, market new lows, consolidation |
| Cup with handle | 2026-01-07 | Breakout on 2026-04-01 over the pivot ₹1,546.90 on volume +53.7% vs normal; last close ₹1,803.50, +16.6% from the pivot | no | clear uptrend, vs market, upper half, above 10wk, handle drop, heavy selling |
| Flat base | 2026-02-19 | Breakout on 2026-04-01 over the pivot ₹1,546.90 on volume +53.7% vs normal; last close ₹1,803.50, +16.6% from the pivot | no | clear uptrend, flat depth |
| Double bottom | 2026-02-19 | Breakout on 2026-03-30 over the pivot ₹1,494.40 on volume +93.7% vs normal; last close ₹1,803.50, +20.7% from the pivot | no | clear uptrend, base length, second bottom, shakeout, upper half, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
