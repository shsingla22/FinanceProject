# MASTEK — Mastek Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-12-09 over the pivot ₹1,541.30 on volume +1125.6% vs normal; last close ₹1,558.40, +1.1% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, flat length, consolidation, rs recovery, rs outperform.

**§11:** +1.1% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/MASTEK.png)

**The market around it.** It ranks 844 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -27.8%, Nifty 500 +1.6%, Nifty Microcap 250 +11.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-05-10 (31.6 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.28x the average day of the 10 weeks before them — heavier — week by week 0.52x → 0.30x → 2.86x (mixed), while the price went +8.2%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (116,225 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 60,491 | 0.52x | +2.4% |
| 2026-12-04 | 5 | 34,978 | 0.30x | -1.6% |
| 2026-12-11 | 5 | 332,730 | 2.86x | +7.4% |
| **The 3 weeks** | 14 | 148,608 | **1.28x** | **+8.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,558.40 | ₹2,243.00 | ₹1,334.20 | 30.5% | ₹1,563.03 | ₹1,644.90 | 125,472 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −8% | 2026-11-19 | ₹1,418.00 |
| base high ₹1,541.30 | 2026-12-07 | ₹1,541.30 |
| Pivot | 2026-12-07 | ₹1,541.30 |
| Breakout | 2026-12-09 | ₹1,609.00 |
| Last close | 2026-12-11 | ₹1,558.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 35.9% under the year's high ₹2,369.00 (2025-11-17) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 13.9% from ₹1,334.20 (2026-03-30) to ₹1,519.10 (2026-11-16) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 4.4%; the stock's usual weekly range 7.3%); ranges 7.0%, 4.7%, 3.1%, 14.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-04) traded 30.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-11); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 16 sessions (3.2 weeks) from 2026-11-16 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 8.0% from the base's high ₹1,541.30 to its low ₹1,418.00 (2026-11-19) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 8.0% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +1.5% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -9.8% from the double bottom pivot ₹1,685.00 (breakout 2026-07-13) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +1125.6% against the 50-day average on 2026-12-09 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,609.00, +4.4% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 6.7% down from the top, 0.1 months from the start (2026-11-16) to the low (2026-11-19) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.2 weeks, 2026-11-16 to 2026-12-08 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 102 (first third = 100); +3.4% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 34.3% over 48 weeks (2025-12-19 → 2026-11-20) and has improved for 3 weeks since; still 32.0% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -6.9%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -5.3% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-07-30 | Breakout on 2026-10-15 over the pivot ₹1,743.00 on volume -50.4% vs normal; last close ₹1,558.40, -10.6% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume, rs in base |
| Cup with handle | 2026-04-22 | Breakout on 2026-07-28 over the pivot ₹1,799.00 on volume +734.0% vs normal; last close ₹1,558.40, -13.4% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, upper half, above 10wk, rs recovery, rs outperform |
| Double bottom | 2026-04-22 | Breakout on 2026-07-28 over the pivot ₹1,799.00 on volume +734.0% vs normal; last close ₹1,558.40, -13.4% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, second bottom, upper half, above 10wk, rs recovery, rs outperform |
| Base on top of base | 2026-07-13 | Breakout on 2026-07-28 over the pivot ₹1,799.00 on volume +734.0% vs normal; last close ₹1,558.40, -13.4% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-06-02 | Breakout on 2026-07-13 over the pivot ₹1,685.00 on volume +240.5% vs normal; last close ₹1,558.40, -7.5% from the pivot | no | clear uptrend, vs market, base length, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
