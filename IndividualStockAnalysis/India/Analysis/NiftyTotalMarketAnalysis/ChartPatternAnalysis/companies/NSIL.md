# NSIL — NALWA SONS INVESTMENT LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 7 sessions; pivot ₹5,380.00 is 7.5% above the last close ₹5,004.00.** Does not qualify — fails clear uptrend, prior uptrend, shakeout, upper half, above 10wk, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/NSIL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,043). It ranks 1,043 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -26.1%, Nifty 500 +1.5%, Nifty Microcap 250 +9.3%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2003-11-17 (23.1 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 2.24x the average day of the 10 weeks before them — heavier — week by week 0.62x → 4.20x → 0.61x (mixed), while the price went +4.0%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (2,265 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 1,402 | 0.62x | -1.1% |
| 2026-12-04 | 5 | 9,512 | 4.20x | +5.7% |
| 2026-12-08 (in progress) | 2 | 1,380 | 0.61x | -0.4% |
| **The 3 weeks** | 11 | 5,084 | **2.24x** | **+4.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹5,004.00 | ₹6,870.00 | ₹4,700.00 | 27.2% | ₹4,977.37 | ₹5,349.76 | 2,983 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹5,837.00 | 2026-08-25 | ₹5,837.00 |
| cup low −19% ₹4,725.00 | 2026-10-27 | ₹4,725.00 |
| Pivot | 2026-11-30 | ₹5,380.00 |
| Last close | 2026-12-08 | ₹5,004.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 33.1% under the year's high ₹8,730.00 (2025-10-17) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 24.2% from ₹4,700.00 (2026-03-30) to ₹5,837.00 (2026-08-25) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 3.4%; the stock's usual weekly range 5.6%); ranges 11.1%, 3.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 42.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 19.1% from the left peak ₹5,837.00 (2026-08-25) to the low ₹4,725.00 (2026-10-27) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 19.1% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 19.1% against the Nifty 500's 9.2% over the same weeks: 2.1x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 8 of the cup's 15 weekly closes (53.3%) in its lower third (≤ ₹5,095.67) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 3.4 months, 2026-08-25 to 2026-12-08 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 7 sessions (1.4 weeks) from 2026-11-30 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹4,960.00 on 2026-12-08, -2.9% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 65.7% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹4,960.00 against the base's midpoint ₹5,281.00 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹4,960.00 against the 10-week average ₹4,977.37 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 7.8% from the pivot ₹5,380.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹5,380.00 is 7.8% below the left peak ₹5,837.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 19.1% down from the top, 2.1 months from the start (2026-08-25) to the low (2026-10-27) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 14.0 weeks, 2026-08-25 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-10-23); 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 85 (first third = 100); -15.2% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 28.9% over 49 weeks (2025-12-19 → 2026-11-27) and has improved for 2 weeks since; still 26.2% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -10.4%, the Nifty 500 +8.0% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -8.6% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-02-10 | Right side of the W forming for 202 sessions; pivot ₹6,050.00 is 20.9% above the last close ₹5,004.00 | no | clear uptrend, base length, heavy selling, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-08-25 | Right side of the W forming for 70 sessions; pivot ₹5,380.00 is 7.5% above the last close ₹5,004.00 | no | clear uptrend, prior uptrend, second bottom, shakeout, upper half, above 10wk, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-02-10 | Breakout on 2026-05-07 over the pivot ₹5,936.80 on volume +10.2% vs normal; last close ₹5,004.00, -15.7% from the pivot — since fallen below the base's last low | no | clear uptrend, rounded, breakout volume, rs recovery, rs outperform |
| Ascending base | 2025-02-21 | Breakout on 2026-02-11 over the pivot ₹6,349.40 on volume +29.5% vs normal; last close ₹5,004.00, -21.2% from the pivot — since fallen below the base's last low | no | clear uptrend, three pullbacks, market pullbacks, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
