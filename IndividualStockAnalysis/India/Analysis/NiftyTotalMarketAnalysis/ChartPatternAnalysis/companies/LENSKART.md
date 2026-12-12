# LENSKART — Lenskart Solutions Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Ascending base: Ascending base forming for 132 sessions; pivot ₹762.75 is 5.7% above the last close ₹721.30 (the same base also meets the flat base rules).** Does not qualify — fails three pullbacks, market pullbacks.

![weekly chart with the general market](../charts/LENSKART.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +69.3%, Nifty 500 +2.0%, Nifty 100 +0.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2025-11-10 (1.1 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.25x the average day of the 10 weeks before them — heavier — week by week 0.64x → 2.09x → 0.38x (mixed), while the price went -3.1%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (8,102,282 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 5,197,596 | 0.64x | -3.5% |
| 2026-12-04 | 5 | 16,896,330 | 2.09x | +0.2% |
| 2026-12-08 (in progress) | 2 | 3,109,566 | 0.38x | +0.2% |
| **The 3 weeks** | 11 | 10,135,560 | **1.25x** | **-3.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹721.30 | ₹762.75 | ₹402.00 | 5.4% | ₹699.21 | ₹623.56 | 7,714,011 |

## The pattern: Ascending base

| Point | Date | Price |
|---|---|---:|
| high 1 | 2026-06-01 | ₹532.50 |
| −9% | 2026-06-24 | ₹482.15 |
| high 2 | 2026-09-18 | ₹725.00 |
| −15% | 2026-10-23 | ₹615.20 |
| high 3 | 2026-11-05 | ₹762.75 |
| −9% | 2026-12-04 | ₹695.60 |
| Pivot | 2026-11-05 | ₹762.75 |
| Last close | 2026-12-08 | ₹721.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 4.5% under the year's high ₹557.65 (2026-04-15) | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 49.5% from ₹356.10 (2025-11-10) to ₹532.50 (2026-06-01) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 4.6%; the stock's usual weekly range 7.7%); ranges 7.2%, 2.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-25) traded 49.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-14, 2026-08-21, 2026-09-04, 2026-12-04); 1 such down week(s) (2026-08-28) | ✅ pass |
| Ascending base · core | Three 10%–20% pullbacks. | 9.5% (2026-06-01 → 2026-06-24); 15.1% (2026-09-18 → 2026-10-23); 8.8% (2026-11-05 → 2026-12-04) | ❌ **fail** |
| Ascending base · core | Each low in price during the sell-off higher than the preceding one. | ₹482.15 → ₹615.20 → ₹695.60 | ✅ pass |
| Market · core | Each pullback occurs due to the general market declining at the time. | Nifty 500 over each pullback: +3.1%; -6.2%; +3.6% | ❌ **fail** |
| Ascending base | It occurs midway along a move up, after the stock has run up off an earlier base. | a base on top of base broke out on 2026-02-27, -0.1% under the first high | ✅ pass |
| Ascending base | Examples run 11 and 13 weeks (SKILL: 9–18 weeks). | 26.2 weeks | ❌ **fail** |
| Pivot and breakout · core | The buy point is as soon as the stock makes a new high after the third pullback; volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 9.5% down from the top, 0.8 months from the start (2026-06-01) to the low (2026-06-24) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 26.4 weeks, 2026-06-01 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-08-28); 3 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-06-12), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 128 then 131 (first third = 100); +31.7% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 6.1% under its 52-week high (2026-10-01) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +42.9%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -4.1% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-27 | Breakout on 2026-08-10 over the pivot ₹575.70 on volume -21.6% vs normal; last close ₹721.30, +25.3% from the pivot | no | second length, market new lows, breakout volume, consolidation |
| Flat base | 2026-04-15 | Breakout on 2026-07-27 over the pivot ₹563.00 on volume -47.8% vs normal; last close ₹721.30, +28.1% from the pivot | no | flat depth, breakout volume |
| Flat base | 2026-02-27 | Breakout on 2026-04-10 over the pivot ₹543.90 on volume +35.8% vs normal; last close ₹721.30, +32.6% from the pivot | no | breakout volume |
| Base on top of base | 2026-02-12 | Breakout on 2026-02-27 over the pivot ₹533.00 on volume +44.8% vs normal; last close ₹721.30, +35.3% from the pivot | no | second length, market new lows, consolidation |
| Double bottom | 2025-12-22 | Breakout on 2026-02-12 over the pivot ₹476.30 on volume +1406.5% vs normal; last close ₹721.30, +51.4% from the pivot | no | vs market, base length, second bottom |
| Flat base | 2025-12-22 | Breakout on 2026-02-12 over the pivot ₹495.00 on volume +1406.5% vs normal; last close ₹721.30, +45.7% from the pivot | no | flat depth |
| Ascending base | 2025-11-13 | Breakout on 2025-12-19 over the pivot ₹448.80; last close ₹721.30, +60.7% from the pivot | no | three pullbacks, market pullbacks |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
