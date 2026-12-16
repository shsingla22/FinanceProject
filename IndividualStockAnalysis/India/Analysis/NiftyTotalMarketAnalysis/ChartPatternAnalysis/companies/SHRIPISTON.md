# SHRIPISTON — SPR Auto Technologies Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 78 sessions; pivot ₹4,843.00 is 2.2% above the last close ₹4,737.90.** Does not qualify — fails flat depth, three bottoms, rs recovery.

![weekly chart with the general market](../charts/SHRIPISTON.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +51.5%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2016-06-02 (10.5 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 2.46x the average day of the 10 weeks before them — heavier — week by week 1.29x → 2.01x → 6.53x (rising), while the price went +16.6%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (68,821 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 89,077 | 1.29x | +3.7% |
| 2026-12-11 | 5 | 138,114 | 2.01x | +2.9% |
| 2026-12-15 (in progress) | 2 | 449,192 | 6.53x | +9.2% |
| **The 3 weeks** | 12 | 169,528 | **2.46x** | **+16.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹4,737.90 | ₹4,843.00 | ₹2,570.70 | 2.2% | ₹4,359.57 | ₹4,262.21 | 84,107 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹4,843.00 | 2026-09-28 | ₹4,843.00 |
| low −16% | 2026-11-30 | ₹4,048.00 |
| Pivot | 2026-09-28 | ₹4,843.00 |
| Last close | 2026-12-15 | ₹4,737.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 95.8% from ₹2,444.80 (2025-08-14) to ₹4,785.80 (2026-08-24) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 4.5%; the stock's usual weekly range 7.5%); ranges 2.9%, 3.6%, 6.0%, 8.6%, 6.8%, 9.7% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 36.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-11, 2026-12-15); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 78 sessions (15.6 weeks) from 2026-08-24 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 16.4% from the base's high ₹4,843.00 to its low ₹4,048.00 (2026-11-30) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 16.4% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -7.8% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +48.2% from the double bottom pivot ₹3,230.00 (breakout 2026-04-10) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 15.4% down from the top, 3.2 months from the start (2026-08-24) to the low (2026-11-30) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 15.6 weeks, 2026-08-24 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 2 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 3 bottom(s) in the lowest quarter of the base (weeks to 2026-09-18, 2026-10-09, 2026-10-30), each after a weekly close back above its midpoint and 3+ weeks after the one before | ❌ **fail** |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 90 (first third = 100); +0.7% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 19.2% over 9 weeks (2026-09-25 → 2026-11-27) and has improved for 3 weeks since; still 6.8% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +26.6%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +4.8% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-28 | Breakout on 2026-12-15 over the pivot ₹4,540.40 on volume +1002.7% vs normal; last close ₹4,737.90, +4.3% from the pivot | no | vs market, base length, handle length, upper half, above 10wk, rs in base, rs recovery |
| Base on top of base | 2026-07-01 | Breakout on 2026-07-21 over the pivot ₹4,421.50 on volume +44.4% vs normal; last close ₹4,737.90, +7.2% from the pivot | no | second length, market new lows, consolidation |
| Base on top of base | 2026-04-10 | Breakout on 2026-06-18 over the pivot ₹3,788.20 on volume +51.2% vs normal; last close ₹4,737.90, +25.1% from the pivot (the same base also meets the flat base rules) | no | market new lows |
| Double bottom | 2026-02-11 | Breakout on 2026-04-10 over the pivot ₹3,230.00 on volume +420.3% vs normal; last close ₹4,737.90, +46.7% from the pivot | no | base length, second bottom |
| Flat base | 2026-02-11 | Breakout on 2026-04-10 over the pivot ₹3,274.10 on volume +420.3% vs normal; last close ₹4,737.90, +44.7% from the pivot | no | flat depth |
| Base on top of base | 2025-12-08 | Breakout on 2026-01-05 over the pivot ₹3,348.80 on volume -16.2% vs normal; last close ₹4,737.90, +41.5% from the pivot | no | clear uptrend, second length, market new lows, breakout volume, consolidation |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
