# ARMANFIN — ARMAN FIN SERV LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Ascending base: Ascending base forming for 23 sessions; pivot ₹1,695.20 is 6.8% above the last close ₹1,587.60 (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, prior uptrend, three pullbacks, higher lows, market pullbacks, rs recovery, rs outperform.

![weekly chart with the general market](../charts/ARMANFIN.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,183). It ranks 1,183 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +9.5%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2016-06-14 (10.5 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.69x the average day of the 10 weeks before them — lighter — week by week 0.57x → 0.57x → 1.29x (rising), while the price went +2.0%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (45,401 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 25,799 | 0.57x | -2.1% |
| 2026-12-11 | 5 | 25,913 | 0.57x | +5.6% |
| 2026-12-15 (in progress) | 2 | 58,485 | 1.29x | -1.3% |
| **The 3 weeks** | 12 | 31,294 | **0.69x** | **+2.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,587.60 | ₹2,158.60 | ₹1,301.00 | 26.5% | ₹1,536.69 | ₹1,747.34 | 40,576 |

## The pattern: Ascending base

| Point | Date | Price |
|---|---|---:|
| high 1 | 2026-11-12 | ₹1,661.90 |
| −9% | 2026-11-23 | ₹1,505.00 |
| high 2 | 2026-11-26 | ₹1,680.90 |
| −10% | 2026-12-02 | ₹1,509.30 |
| high 3 | 2026-12-10 | ₹1,695.20 |
| −11% | 2026-12-14 | ₹1,505.00 |
| Pivot | 2026-12-10 | ₹1,695.20 |
| Last close | 2026-12-15 | ₹1,587.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 23.0% under the year's high ₹2,158.60 (2026-08-13) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 27.7% from ₹1,301.00 (2026-03-09) to ₹1,661.90 (2026-11-12) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 1 (range ≤ 5.2%; the stock's usual weekly range 8.7%); ranges 5.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-20) traded 70.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Ascending base · core | Three 10%–20% pullbacks. | 9.4% (2026-11-12 → 2026-11-23); 10.2% (2026-11-26 → 2026-12-02); 11.2% (2026-12-10 → 2026-12-14) | ❌ **fail** |
| Ascending base · core | Each low in price during the sell-off higher than the preceding one. | ₹1,505.00 → ₹1,509.30 → ₹1,505.00 | ❌ **fail** |
| Market · core | Each pullback occurs due to the general market declining at the time. | Nifty 500 over each pullback: -0.5%; -0.1%; +0.5% | ❌ **fail** |
| Ascending base | It occurs midway along a move up, after the stock has run up off an earlier base. | a base on top of base broke out on 2026-07-13, -12.8% under the first high | ✅ pass |
| Ascending base | Examples run 11 and 13 weeks (SKILL: 9–18 weeks). | 4.4 weeks | ❌ **fail** |
| Pivot and breakout · core | The buy point is as soon as the stock makes a new high after the third pullback; volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 9.4% down from the top, 0.4 months from the start (2026-11-12) to the low (2026-11-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.6 weeks, 2026-11-12 to 2026-12-15 — a square box (4–7 weeks, 9.4% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-13), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 101 (first third = 100); -0.4% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 28.8% over 13 weeks (2026-09-04 → 2026-12-04) and has improved for 2 weeks since; still 26.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -4.3%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -4.2% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-08-13 | Breakout on 2026-09-04 over the pivot ₹2,045.00 on volume -14.9% vs normal; last close ₹1,587.60, -22.4% from the pivot — since fallen below the base's last low | no | vs market, rounded, base length, shakeout, upper half, above 10wk, breakout volume, consolidation |
| Base on top of base | 2026-05-11 | Breakout on 2026-07-13 over the pivot ₹1,906.60 on volume +231.4% vs normal; last close ₹1,587.60, -16.7% from the pivot | no | clear uptrend, market new lows |
| Cup with handle | 2026-02-16 | Breakout on 2026-05-05 over the pivot ₹1,652.20 on volume +307.8% vs normal; last close ₹1,587.60, -3.9% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, rs outperform |
| Base on top of base | 2026-04-10 | Breakout on 2026-05-05 over the pivot ₹1,652.20 on volume +307.8% vs normal; last close ₹1,587.60, -3.9% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows, consolidation, rs in base, rs outperform |
| Double bottom | 2026-02-16 | Breakout on 2026-04-07 over the pivot ₹1,538.00 on volume -18.4% vs normal; last close ₹1,587.60, +3.2% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume, consolidation |
| Base on top of base | 2026-01-07 | Breakout on 2026-02-16 over the pivot ₹1,690.00 on volume +341.7% vs normal; last close ₹1,587.60, -6.1% from the pivot (the same base also meets the flat base rules) | no | on top |
| Ascending base | 2026-01-07 | Breakout on 2026-02-16 over the pivot ₹1,675.50 on volume +341.7% vs normal; last close ₹1,587.60, -5.2% from the pivot | no | clear uptrend, three pullbacks, market pullbacks |
| Double bottom | 2025-11-17 | Breakout on 2026-01-07 over the pivot ₹1,599.00 on volume +152.5% vs normal; last close ₹1,587.60, -0.7% from the pivot | no | vs market, base length, second bottom, shakeout, upper half, above 10wk, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
