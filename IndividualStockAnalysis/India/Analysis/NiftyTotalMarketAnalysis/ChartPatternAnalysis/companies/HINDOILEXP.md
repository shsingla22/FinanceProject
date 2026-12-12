# HINDOILEXP — HINDUSTAN OIL EXPLORATION

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 14 sessions; pivot ₹235.00 is 5.8% above the last close ₹222.05.** Does not qualify — fails depth, vs market, base length, consolidation.

![weekly chart with the general market](../charts/HINDOILEXP.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,125). It ranks 1,125 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +46.9%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2003-09-23 (23.2 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.52x the average day of the 10 weeks before them — lighter — week by week 0.65x → 0.50x → 0.28x (falling), while the price went +2.4%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,465,132 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 949,896 | 0.65x | +0.6% |
| 2026-12-04 | 5 | 737,881 | 0.50x | +0.3% |
| 2026-12-08 (in progress) | 2 | 406,666 | 0.28x | +1.5% |
| **The 3 weeks** | 11 | 754,756 | **0.52x** | **+2.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹222.05 | ₹238.89 | ₹117.50 | 7.0% | ₹187.63 | ₹172.61 | 1,445,972 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹238.89 | 2026-11-18 | ₹238.89 |
| 1st bottom | 2026-11-19 | ₹212.10 |
| middle of the W | 2026-11-30 | ₹235.00 |
| 2nd bottom +0.8% | 2026-12-07 | ₹213.80 |
| Pivot | 2026-11-30 | ₹235.00 |
| Last close | 2026-12-08 | ₹222.05 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 103.3% from ₹117.50 (2026-03-30) to ₹238.89 (2026-11-18) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 1 (range ≤ 4.5%; the stock's usual weekly range 7.6%); ranges 4.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-04) traded 22.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-20); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 11.2% from the peak ₹238.89 (2026-11-18) to the low ₹212.10 | ❌ **fail** |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 11.2% while the Nifty 500 did not fall at all over the same weeks | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 0.7 months, 2026-11-18 to 2026-12-08 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹213.80 (2026-12-07) is +0.8% against the first ₹212.10 (2026-11-19) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹235.00 (2026-11-30) is 1.6% below the peak ₹238.89 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹235.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 11.2% down from the top, 0.6 months from the start (2026-11-18) to the second bottom (2026-12-07) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.8 weeks, 2026-11-18 to 2026-12-08 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 101 (first third = 100); +1.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-12-08) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +25.4%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +30.7% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-09-09 | Breakout on 2026-11-16 over the pivot ₹201.44 on volume +1187.7% vs normal; last close ₹222.05, +10.2% from the pivot | no | clear uptrend, on top |
| Base on top of base | 2026-06-09 | Breakout on 2026-09-09 over the pivot ₹194.99 on volume +190.2% vs normal; last close ₹222.05, +13.9% from the pivot | no | clear uptrend, on top, market new lows |
| Double bottom | 2026-06-09 | Breakout on 2026-09-03 over the pivot ₹169.50 on volume +5987.0% vs normal; last close ₹222.05, +31.0% from the pivot | no | clear uptrend, vs market, rs in base, rs recovery |
| Flat base | 2026-07-23 | Breakout on 2026-09-03 over the pivot ₹174.99 on volume +5987.0% vs normal; last close ₹222.05, +26.9% from the pivot | no | clear uptrend, rs recovery |
| Double bottom | 2026-07-23 | Breakout on 2026-09-01 over the pivot ₹168.80 on volume +433.2% vs normal; last close ₹222.05, +31.5% from the pivot | no | clear uptrend, depth, vs market, base length, rs recovery |
| Flat base | 2026-04-17 | Breakout on 2026-06-09 over the pivot ₹181.60 on volume +42.2% vs normal; last close ₹222.05, +22.3% from the pivot | no | clear uptrend, flat depth, sideways |
| Double bottom | 2026-05-13 | Breakout on 2026-06-08 over the pivot ₹175.87 on volume +49.4% vs normal; last close ₹222.05, +26.3% from the pivot | no | clear uptrend, depth, vs market, base length, consolidation |
| Double bottom | 2025-09-17 | Breakout on 2026-03-09 over the pivot ₹163.39 on volume +1522.9% vs normal; last close ₹222.05, +35.9% from the pivot | no | clear uptrend, prior uptrend, vs market, second bottom, rs in base, rs recovery, rs outperform |
| Flat base | 2025-12-09 | Breakout on 2026-03-09 over the pivot ₹163.39 on volume +1522.9% vs normal; last close ₹222.05, +35.9% from the pivot | no | clear uptrend, prior uptrend, flat depth, sideways, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
