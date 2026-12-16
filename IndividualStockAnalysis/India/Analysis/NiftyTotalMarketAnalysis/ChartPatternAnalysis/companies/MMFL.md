# MMFL — MM FORGINGS LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-12-09 over the pivot ₹714.80 on volume +146.6% vs normal; last close ₹738.65, +3.3% from the pivot.** Does not qualify — fails flat length, flat depth, consolidation.

**§11:** +3.3% from the pivot, its RS line at a 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/MMFL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,018). It ranks 1,018 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +105.2%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2006-12-20 (20.0 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.03x the average day of the 10 weeks before them — about the same — week by week 0.68x → 1.24x → 1.35x (rising), while the price went +16.9%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (262,788 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 179,040 | 0.68x | +6.7% |
| 2026-12-11 | 5 | 326,412 | 1.24x | +4.1% |
| 2026-12-15 (in progress) | 2 | 353,826 | 1.35x | +5.3% |
| **The 3 weeks** | 12 | 269,576 | **1.03x** | **+16.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹738.65 | ₹749.70 | ₹341.35 | 1.5% | ₹623.86 | ₹577.05 | 298,691 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −17% | 2026-11-25 | ₹595.25 |
| base high ₹714.80 | 2026-12-08 | ₹714.80 |
| Pivot | 2026-12-08 | ₹714.80 |
| Breakout | 2026-12-09 | ₹719.80 |
| Last close | 2026-12-15 | ₹738.65 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 138.0% from ₹295.40 (2025-11-11) to ₹703.00 (2026-11-17) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 5.5%; the stock's usual weekly range 9.1%); ranges 11.5%, 8.3%, 11.5%, 9.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 49.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 15 sessions (3.0 weeks) from 2026-11-17 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 16.7% from the base's high ₹714.80 to its low ₹595.25 (2026-11-25) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 16.7% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +5.2% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +51.9% from the double bottom pivot ₹462.90 (breakout 2026-06-15) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +146.6% against the 50-day average on 2026-12-09 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹719.80, +0.7% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 15.3% down from the top, 0.3 months from the start (2026-11-17) to the low (2026-11-25) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.0 weeks, 2026-11-17 to 2026-12-08 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 105 then 104 (first third = 100); +2.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 4.3% under its 52-week high (2026-11-13) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +48.3%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +25.2% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-21 | Breakout on 2026-08-06 over the pivot ₹576.00 on volume +321.1% vs normal; last close ₹738.65, +28.2% from the pivot | no | second length, market new lows, consolidation |
| Flat base | 2026-04-22 | Breakout on 2026-07-21 over the pivot ₹538.40 on volume +67.2% vs normal; last close ₹738.65, +37.2% from the pivot | no | flat depth |
| Base on top of base | 2026-06-15 | Breakout on 2026-07-02 over the pivot ₹481.90 on volume +831.2% vs normal; last close ₹738.65, +53.3% from the pivot | no | second length, market new lows, consolidation |
| Double bottom | 2026-04-22 | Breakout on 2026-06-15 over the pivot ₹462.90 on volume +79.8% vs normal; last close ₹738.65, +59.6% from the pivot | no | vs market, base length, upper half, above 10wk |
| Flat base | 2026-01-05 | Breakout on 2026-02-03 over the pivot ₹439.20 on volume +14.8% vs normal; last close ₹738.65, +68.2% from the pivot | no | clear uptrend, flat length, flat depth, breakout volume, consolidation |
| Base on top of base | 2025-12-17 | Breakout on 2026-01-02 over the pivot ₹384.95 on volume +331.4% vs normal; last close ₹738.65, +91.9% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery, rs outperform |
| Base on top of base | 2025-12-02 | Breakout on 2025-12-17 over the pivot ₹367.95 on volume +189.0% vs normal; last close ₹738.65, +100.7% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
