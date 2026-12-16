# FINCABLES — Finolex Cables Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 25 sessions; pivot ₹1,324.00 is 17.1% above the last close ₹1,130.20.** Does not qualify — fails vs market, rounded, base length, upper half, above 10wk, handle drop, rs in base, rs recovery.

![weekly chart with the general market](../charts/FINCABLES.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +55.6%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-02-15 (31.8 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.62x the average day of the 10 weeks before them — lighter — week by week 0.51x → 0.83x → 0.40x (mixed), while the price went -4.5%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,056,995 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 539,919 | 0.51x | -0.8% |
| 2026-12-11 | 5 | 874,132 | 0.83x | +1.7% |
| 2026-12-15 (in progress) | 2 | 423,528 | 0.40x | -5.4% |
| **The 3 weeks** | 12 | 659,776 | **0.62x** | **-4.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,130.20 | ₹1,499.00 | ₹700.80 | 24.6% | ₹1,205.92 | ₹1,197.39 | 1,018,322 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,499.00 | 2026-10-08 | ₹1,499.00 |
| cup low −30% ₹1,052.60 | 2026-10-23 | ₹1,052.60 |
| Pivot | 2026-11-09 | ₹1,324.00 |
| Last close | 2026-12-15 | ₹1,130.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 113.9% from ₹700.80 (2026-01-30) to ₹1,499.00 (2026-10-08) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.4%; the stock's usual weekly range 7.4%); ranges 9.5%, 9.8%, 5.3%, 8.4%, 8.4%, 7.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 42.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 1 such down week(s) (2026-11-13) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 29.8% from the left peak ₹1,499.00 (2026-10-08) to the low ₹1,052.60 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 29.8% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 29.8% against the Nifty 500's 3.8% over the same weeks: 7.9x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 6 weekly closes (33.3%) in its lower third (≤ ₹1,201.40) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.2 months, 2026-10-08 to 2026-12-15 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 25 sessions (5.0 weeks) from 2026-11-09 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,123.20 on 2026-12-15, 6.7% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 51.4% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,123.20 against the base's midpoint ₹1,275.80 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,123.20 against the 10-week average ₹1,205.92 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 15.2% from the pivot ₹1,324.00 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,324.00 is 11.7% below the left peak ₹1,499.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 29.8% down from the top, 0.5 months from the start (2026-10-08) to the low (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 9.4 weeks, 2026-10-08 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-11-13); 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 91 then 85 (first third = 100); -26.5% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 30.0% over 11 weeks (2026-10-01 → 2026-12-15) and has improved for 0 weeks since; still 30.0% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +8.2%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -16.2% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-09 | Flat base forming for 25 sessions; pivot ₹1,324.00 is 17.1% above the last close ₹1,130.20 | no | clear uptrend, flat depth, rs in base, rs recovery |
| Ascending base | 2026-06-05 | Breakout on 2026-11-08 over the pivot ₹1,224.50 on volume +506.4% vs normal; last close ₹1,130.20, -7.7% from the pivot | no | clear uptrend, three pullbacks, higher lows, market pullbacks, rs recovery, rs outperform |
| Flat base | 2026-08-12 | Breakout on 2026-09-10 over the pivot ₹1,376.00 on volume +93.1% vs normal; last close ₹1,130.20, -17.9% from the pivot — since fallen below the base's last low | no | flat length |
| Double bottom | 2026-08-12 | Breakout on 2026-09-09 over the pivot ₹1,339.30 on volume +158.9% vs normal; last close ₹1,130.20, -15.6% from the pivot | no | vs market, base length |
| Flat base | 2026-05-27 | Breakout on 2026-06-22 over the pivot ₹1,184.80 on volume +20.1% vs normal; last close ₹1,130.20, -4.6% from the pivot | no | flat length, flat depth, breakout volume, consolidation |
| Base on top of base | 2026-02-10 | Breakout on 2026-02-26 over the pivot ₹844.60 on volume +451.3% vs normal; last close ₹1,130.20, +33.8% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery, rs outperform |
| Flat base | 2025-12-22 | Breakout on 2026-02-10 over the pivot ₹797.00 on volume +579.1% vs normal; last close ₹1,130.20, +41.8% from the pivot | no | clear uptrend, prior uptrend, rs recovery, rs outperform |
| Double bottom | 2025-12-22 | Breakout on 2026-02-09 over the pivot ₹791.35 on volume +71.2% vs normal; last close ₹1,130.20, +42.8% from the pivot | no | clear uptrend, prior uptrend, base length, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
