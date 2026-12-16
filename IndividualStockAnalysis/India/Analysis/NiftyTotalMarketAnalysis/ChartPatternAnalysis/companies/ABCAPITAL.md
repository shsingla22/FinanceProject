# ABCAPITAL — Aditya Birla Capital Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-06-22 over the pivot ₹377.25 on volume +141.1% vs normal; last close ₹411.35, +9.0% from the pivot.** Qualifies — every core rule passes.

**§11:** +9.0% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/ABCAPITAL.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +13.0%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2017-09-01 (9.3 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings). It made its 52-week low ₹287.70 on 2026-04-02, with the Nifty 500 in a correction, and is +43.0% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.96x the average day of the 10 weeks before them — about the same — week by week 1.43x → 0.71x → 0.41x (falling), while the price went +0.3%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (3,303,501 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 4,737,943 | 1.43x | +2.6% |
| 2026-12-11 | 5 | 2,357,402 | 0.71x | -1.7% |
| 2026-12-15 (in progress) | 2 | 1,364,418 | 0.41x | -0.6% |
| **The 3 weeks** | 12 | 3,183,797 | **0.96x** | **+0.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹411.35 | ₹430.70 | ₹287.70 | 4.5% | ₹398.07 | ₹393.96 | 3,304,544 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −11% | 2026-06-11 | ₹334.80 |
| base high ₹377.25 | 2026-06-19 | ₹377.25 |
| Pivot | 2026-06-19 | ₹377.25 |
| Breakout | 2026-06-22 | ₹391.95 |
| Last close | 2026-12-15 | ₹411.35 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 99.5% from ₹188.41 (2025-05-07) to ₹375.95 (2026-05-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.7%; the stock's usual weekly range 6.2%); ranges 6.7%, 5.7%, 2.7%, 7.2%, 6.8%, 3.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-12) traded 49.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 31 sessions (6.2 weeks) from 2026-05-07 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 11.3% from the base's high ₹377.25 to its low ₹334.80 (2026-06-11) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 11.3% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +2.9% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +141.1% against the 50-day average on 2026-06-22 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹391.95, +3.9% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 10.9% down from the top, 1.1 months from the start (2026-05-07) to the low (2026-06-11) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 6.2 weeks, 2026-05-07 to 2026-06-19 — a flat base of 5+ weeks | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-05-08, 2026-06-05), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 101 then 102 (first third = 100); +3.4% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-06-19) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-06-19: the stock +3.6%, the Nifty 500 -2.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +3.4% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-25 | Flat base forming for 15 sessions; pivot ₹427.45 is 3.9% above the last close ₹411.35 | no | flat length, consolidation, rs in base |
| Double bottom | 2026-08-03 | Breakout on 2026-09-18 over the pivot ₹407.40 on volume +103.2% vs normal; last close ₹411.35, +1.0% from the pivot | no | depth, vs market, base length, upper half, above 10wk |
| Base on top of base | 2026-07-06 | Breakout on 2026-08-03 over the pivot ₹413.00 on volume +271.7% vs normal; last close ₹411.35, -0.4% from the pivot (the same base also meets the flat base rules) | no | market new lows |
| Ascending base | 2026-03-25 | Breakout on 2026-06-22 over the pivot ₹375.95 on volume +141.1% vs normal; last close ₹411.35, +9.4% from the pivot | no | clear uptrend, three pullbacks, higher lows |
| Double bottom | 2026-05-07 | Breakout on 2026-06-16 over the pivot ₹369.80 on volume -25.8% vs normal; last close ₹411.35, +11.2% from the pivot | no | depth, base length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
