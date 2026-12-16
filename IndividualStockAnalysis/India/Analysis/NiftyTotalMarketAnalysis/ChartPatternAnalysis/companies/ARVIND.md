# ARVIND — Arvind Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 34 sessions; pivot ₹559.60 is 1.5% above the last close ₹551.10.** Does not qualify — fails clear uptrend, rs recovery.

![weekly chart with the general market](../charts/ARVIND.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +68.4%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-02-08 (31.8 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.30x the average day of the 10 weeks before them — heavier — week by week 0.72x → 1.58x → 2.05x (rising), while the price went +7.0%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (633,845 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 459,508 | 0.72x | -3.6% |
| 2026-12-11 | 5 | 999,521 | 1.58x | +5.1% |
| 2026-12-15 (in progress) | 2 | 1,299,118 | 2.05x | +5.6% |
| **The 3 weeks** | 12 | 824,449 | **1.30x** | **+7.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹551.10 | ₹607.15 | ₹286.00 | 9.2% | ₹511.50 | ₹526.61 | 697,083 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −13% | 2026-12-04 | ₹486.60 |
| base high ₹559.60 | 2026-12-15 | ₹559.60 |
| Pivot | 2026-12-15 | ₹559.60 |
| Last close | 2026-12-15 | ₹551.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 11.4% under the year's high ₹607.15 (2026-09-09) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 88.1% from ₹286.00 (2026-01-12) to ₹538.00 (2026-10-28) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.7%; the stock's usual weekly range 7.9%); ranges 4.3%, 5.2%, 7.0%, 10.0%, 11.4%, 5.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 50.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-11); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 34 sessions (6.8 weeks) from 2026-10-28 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 13.0% from the base's high ₹559.60 to its low ₹486.60 (2026-12-04) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 13.0% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +5.7% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -2.7% from the double bottom pivot ₹553.00 (breakout 2026-08-07) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 9.6% down from the top, 1.2 months from the start (2026-10-28) to the low (2026-12-04) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 6.8 weeks, 2026-10-28 to 2026-12-15 — a flat base of 5+ weeks | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-10-30, 2026-12-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 102 (first third = 100); +1.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 18.0% over 12 weeks (2026-09-11 → 2026-12-04) and has improved for 2 weeks since; still 9.5% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +10.5%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +7.1% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-11 | Breakout on 2026-09-08 over the pivot ₹578.00 on volume +32.2% vs normal; last close ₹551.10, -4.7% from the pivot | no | market new lows, breakout volume |
| Double bottom | 2026-06-30 | Breakout on 2026-08-07 over the pivot ₹553.00 on volume -25.1% vs normal; last close ₹551.10, -0.3% from the pivot | no | vs market, base length, breakout volume, consolidation, rs in base |
| Base on top of base | 2026-05-19 | Breakout on 2026-06-24 over the pivot ₹527.85 on volume +133.1% vs normal; last close ₹551.10, +4.4% from the pivot | no | clear uptrend, market new lows |
| Base on top of base | 2026-04-08 | Breakout on 2026-05-07 over the pivot ₹418.95 on volume +2945.9% vs normal; last close ₹551.10, +31.5% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows, consolidation |
| Cup with handle | 2026-02-13 | Breakout on 2026-04-06 over the pivot ₹373.00 on volume -31.1% vs normal; last close ₹551.10, +47.7% from the pivot | no | clear uptrend, rounded, base length, upper half, above 10wk, breakout volume, consolidation |
| Double bottom | 2026-02-13 | Breakout on 2026-04-06 over the pivot ₹373.00 on volume -31.1% vs normal; last close ₹551.10, +47.7% from the pivot | no | clear uptrend, base length, second bottom, breakout volume, consolidation |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
