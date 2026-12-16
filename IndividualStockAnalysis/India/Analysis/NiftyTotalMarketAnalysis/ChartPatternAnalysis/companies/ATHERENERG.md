# ATHERENERG — Ather Energy Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-12-08 over the pivot ₹2,021.50 on volume -3.3% vs normal; last close ₹2,061.00, +2.0% from the pivot.** Does not qualify — fails flat length, breakout volume, consolidation.

**§11:** +1.9% from the pivot, its RS line at a 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/ATHERENERG.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +217.7%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2025-05-06 (1.6 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.44x the average day of the 10 weeks before them — lighter — week by week 0.42x → 0.49x → 0.37x (mixed), while the price went +9.1%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (3,491,538 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 1,458,082 | 0.42x | +3.1% |
| 2026-12-11 | 5 | 1,717,550 | 0.49x | +3.9% |
| 2026-12-15 (in progress) | 2 | 1,281,340 | 0.37x | +1.9% |
| **The 3 weeks** | 12 | 1,536,736 | **0.44x** | **+9.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,061.00 | ₹2,063.60 | ₹589.00 | 0.1% | ₹1,822.77 | ₹1,487.35 | 2,906,941 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹2,021.50 | 2026-11-16 | ₹2,021.50 |
| low −8% | 2026-11-25 | ₹1,861.00 |
| Pivot | 2026-11-16 | ₹2,021.50 |
| Breakout | 2026-12-08 | ₹2,032.90 |
| Last close | 2026-12-15 | ₹2,061.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 243.2% from ₹589.00 (2026-01-21) to ₹2,021.50 (2026-11-16) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 5.9%; the stock's usual weekly range 9.8%); ranges 8.3%, 7.0%, 5.5%, 7.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-04) traded 80.7% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 15 sessions (3.0 weeks) from 2026-11-16 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 7.9% from the base's high ₹2,021.50 to its low ₹1,861.00 (2026-11-25) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 7.9% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +2.1% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | -3.3% against the 50-day average on 2026-12-08 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹2,032.90, +0.6% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 7.9% down from the top, 0.3 months from the start (2026-11-16) to the low (2026-11-25) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.0 weeks, 2026-11-16 to 2026-12-07 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 102 then 100 (first third = 100); -0.5% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 2.5% under its 52-week high (2026-11-13) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-07: the stock +87.4%, the Nifty 500 +7.9% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -0.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-06-03 | Breakout on 2026-06-29 over the pivot ₹1,069.00 on volume +144.3% vs normal; last close ₹2,061.00, +92.8% from the pivot | no | second length, market new lows, consolidation |
| Base on top of base | 2026-04-13 | Breakout on 2026-06-03 over the pivot ₹1,003.90 on volume +160.3% vs normal; last close ₹2,061.00, +105.3% from the pivot (the same base also meets the flat base rules) | no | short advance, market new lows |
| Cup with handle | 2026-01-01 | Breakout on 2026-03-18 over the pivot ₹749.50 on volume +189.1% vs normal; last close ₹2,061.00, +175.0% from the pivot | no | vs market, base length, upper half, above 10wk, handle drop |
| Double bottom | 2025-10-21 | Breakout on 2026-03-18 over the pivot ₹749.50 on volume +189.1% vs normal; last close ₹2,061.00, +175.0% from the pivot | no | vs market, second bottom, upper half, above 10wk, handle drop |
| Flat base | 2026-02-19 | Breakout on 2026-03-18 over the pivot ₹749.50 on volume +189.1% vs normal; last close ₹2,061.00, +175.0% from the pivot | no | flat length, consolidation |
| Flat base | 2025-12-01 | Breakout on 2025-12-31 over the pivot ₹747.95 on volume -47.1% vs normal; last close ₹2,061.00, +175.6% from the pivot | no | flat length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
