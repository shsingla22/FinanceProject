# MSPL — MSP STEEL & POWER LTD.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 8 sessions; pivot ₹33.90 is 9.3% above the last close ₹31.02.** Does not qualify — fails clear uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, consolidation, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/MSPL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,197). It ranks 1,197 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -16.7%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2005-07-18 (21.4 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 3.42x the average day of the 10 weeks before them — heavier — week by week 6.94x → 1.47x → 1.23x (falling), while the price went -1.2%: **heavier volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (855,713 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 5,941,242 | 6.94x | +2.0% |
| 2026-12-04 | 5 | 1,255,849 | 1.47x | -0.7% |
| 2026-12-08 (in progress) | 2 | 1,050,488 | 1.23x | -2.5% |
| **The 3 weeks** | 11 | 2,922,290 | **3.42x** | **-1.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹31.02 | ₹46.12 | ₹26.25 | 32.7% | ₹31.25 | ₹35.48 | 1,331,531 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹34.88 | 2026-11-13 | ₹34.88 |
| cup low −15% ₹29.50 | 2026-11-26 | ₹29.50 |
| Pivot | 2026-11-27 | ₹33.90 |
| Last close | 2026-12-08 | ₹31.02 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 24.4% under the year's high ₹46.12 (2026-06-22) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 32.9% from ₹26.25 (2026-03-30) to ₹34.88 (2026-11-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 5.6%; the stock's usual weekly range 9.3%); ranges 13.7%, 6.9%, 5.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 74.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-27); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 15.4% from the left peak ₹34.88 (2026-11-13) to the low ₹29.50 (2026-11-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 15.4% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 15.4% against the Nifty 500's 1.4% over the same weeks: 10.9x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 0 of the cup's 3 weekly closes (0.0%) in its lower third (≤ ₹31.29) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.8 months, 2026-11-13 to 2026-12-08 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 8 sessions (1.6 weeks) from 2026-11-27 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹30.94 on 2026-12-08, -4.1% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 124.9% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹30.94 against the base's midpoint ₹32.19 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹30.94 against the 10-week average ₹31.25 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 8.7% from the pivot ₹33.90 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹33.90 is 2.8% below the left peak ₹34.88 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 15.4% down from the top, 0.4 months from the start (2026-11-13) to the low (2026-11-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.4 weeks, 2026-11-13 to 2026-12-08 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-13), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 94 (first third = 100); -10.5% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 33.3% over 25 weeks (2026-06-19 → 2026-12-08) and has improved for 0 weeks since; still 33.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -23.5%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -5.7% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-13 | Right side of the W forming for 17 sessions; pivot ₹33.90 is 9.3% above the last close ₹31.02 (another base of the same kind, from 2026-09-03, forming too) | no | clear uptrend, vs market, base length, second bottom, consolidation, rs in base, rs recovery, rs outperform |
| Flat base | 2026-11-13 | Flat base forming for 17 sessions; pivot ₹34.88 is 12.4% above the last close ₹31.02 | no | clear uptrend, flat length, flat depth, consolidation, rs in base, rs recovery, rs outperform |
| Cup with handle | 2025-12-31 | Breakout on 2026-05-04 over the pivot ₹36.36 on volume +9.2% vs normal; last close ₹31.02, -14.7% from the pivot — since fallen below the base's last low | no | clear uptrend, rounded, breakout volume, rs recovery |
| Base on top of base | 2026-04-08 | Breakout on 2026-05-04 over the pivot ₹36.36 on volume +9.2% vs normal; last close ₹31.02, -14.7% from the pivot — since fallen below the base's last low | no | clear uptrend, second length, market new lows, breakout volume, consolidation, rs recovery |
| Double bottom | 2025-09-15 | Breakout on 2026-04-08 over the pivot ₹33.69 on volume +55.1% vs normal; last close ₹31.02, -7.9% from the pivot | no | clear uptrend, base length, second bottom, middle, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
