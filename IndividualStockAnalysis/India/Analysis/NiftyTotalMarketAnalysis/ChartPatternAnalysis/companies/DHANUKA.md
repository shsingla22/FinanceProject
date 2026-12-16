# DHANUKA — DHANUKA AGRITECH LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 32 sessions; pivot ₹1,023.40 is 18.2% above the last close ₹866.05.** Does not qualify — fails clear uptrend, prior uptrend, rounded, handle length, upper half, above 10wk, handle drop, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/DHANUKA.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 893). It ranks 893 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -28.6%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2011-06-29 (15.5 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.34x the average day of the 10 weeks before them — lighter — week by week 0.20x → 0.38x → 0.61x (rising), while the price went -5.0%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (98,301 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 19,668 | 0.20x | -0.8% |
| 2026-12-11 | 5 | 37,715 | 0.38x | -0.5% |
| 2026-12-15 (in progress) | 2 | 59,966 | 0.61x | -3.8% |
| **The 3 weeks** | 12 | 33,904 | **0.34x** | **-5.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹866.05 | ₹1,256.90 | ₹820.00 | 31.1% | ₹901.43 | ₹978.59 | 96,596 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,053.60 | 2026-08-11 | ₹1,053.60 |
| cup low −22% ₹820.00 | 2026-10-26 | ₹820.00 |
| Pivot | 2026-10-30 | ₹1,023.40 |
| Last close | 2026-12-15 | ₹866.05 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 46.7% under the year's high ₹1,975.00 (2025-08-01) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 18.4% from ₹889.60 (2026-03-30) to ₹1,053.60 (2026-08-11) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.7%; the stock's usual weekly range 6.1%); ranges 5.6%, 6.4%, 6.0%, 2.9%, 3.9%, 6.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-16) traded 40.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 22.2% from the left peak ₹1,053.60 (2026-08-11) to the low ₹820.00 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 22.2% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.2% against the Nifty 500's 9.5% over the same weeks: 2.3x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 3 of the cup's 12 weekly closes (25.0%) in its lower third (≤ ₹897.87) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.1 months, 2026-08-11 to 2026-12-15 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 32 sessions (6.4 weeks) from 2026-10-30 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹854.00 on 2026-12-15, 0.7% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 73.8% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹854.00 against the base's midpoint ₹936.80 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹854.00 against the 10-week average ₹901.43 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 16.6% from the pivot ₹1,023.40 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,023.40 is 2.9% below the left peak ₹1,053.60 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 22.2% down from the top, 2.5 months from the start (2026-08-11) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 17.4 weeks, 2026-08-11 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-09), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 88 (first third = 100); -16.4% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 30.9% over 30 weeks (2026-05-22 → 2026-12-15) and has improved for 0 weeks since; still 30.9% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -19.4%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -9.7% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2025-09-29 | Right side of the W forming for 300 sessions; pivot ₹1,248.00 is 44.1% above the last close ₹866.05 | no | clear uptrend, vs market, base length, second bottom, middle, wide loose, heavy selling, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-10-30 | Right side of the W forming for 32 sessions; pivot ₹945.00 is 9.1% above the last close ₹866.05 | no | clear uptrend, prior uptrend, vs market, base length, consolidation, rs in base, rs recovery, rs outperform |
| Flat base | 2026-10-30 | Flat base forming for 32 sessions; pivot ₹1,023.40 is 18.2% above the last close ₹866.05 | no | clear uptrend, prior uptrend, flat depth, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-05-04 | Breakout on 2026-05-19 over the pivot ₹1,125.00 on volume +6842.4% vs normal; last close ₹866.05, -23.0% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery, rs outperform |
| Flat base | 2026-03-18 | Breakout on 2026-04-22 over the pivot ₹1,044.70 on volume +98.1% vs normal; last close ₹866.05, -17.1% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat length, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
