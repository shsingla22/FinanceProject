# THOMASCOOK — Thomas Cook (India) Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 7 sessions; pivot ₹139.80 is 5.1% above the last close ₹133.04.** Does not qualify — fails vs market, rounded, base length, upper half, consolidation, rs recovery.

![weekly chart with the general market](../charts/THOMASCOOK.png)

**The market around it.** It ranks 849 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -5.9%, Nifty 500 +1.6%, Nifty Microcap 250 +11.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2000-06-07 (26.5 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 17.76x the average day of the 10 weeks before them — heavier — week by week 53.46x → 4.67x → 2.29x (falling), while the price went +16.0%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (882,751 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 47,189,694 | 53.46x | +11.2% |
| 2026-12-04 | 5 | 4,119,748 | 4.67x | +4.2% |
| 2026-12-11 | 5 | 2,018,810 | 2.29x | +0.2% |
| **The 3 weeks** | 14 | 15,675,112 | **17.76x** | **+16.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹133.04 | ₹155.00 | ₹85.25 | 14.2% | ₹109.19 | ₹105.84 | 5,097,350 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹155.00 | 2026-11-25 | ₹155.00 |
| cup low −21% ₹123.00 | 2026-11-30 | ₹123.00 |
| Pivot | 2026-12-03 | ₹139.80 |
| Last close | 2026-12-11 | ₹133.04 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 4.1% under the year's high ₹161.70 (2025-11-21); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 81.8% from ₹85.25 (2026-10-30) to ₹155.00 (2026-11-25) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 5.2%; the stock's usual weekly range 8.7%); ranges 12.6%, 7.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-04) traded 19.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 20.6% from the left peak ₹155.00 (2026-11-25) to the low ₹123.00 (2026-11-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 20.6% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 20.6% against the Nifty 500's 0.6% over the same weeks: 36.3x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 2 weekly closes (100.0%) in its lower third (≤ ₹133.67) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.5 months, 2026-11-25 to 2026-12-11 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 7 sessions (1.4 weeks) from 2026-12-03 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹129.41 on 2026-12-11, 0.6% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 32.9% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹129.41 against the base's midpoint ₹139.00 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹129.41 against the 10-week average ₹109.19 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 7.4% from the pivot ₹139.80 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹139.80 is 9.8% below the left peak ₹155.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 20.6% down from the top, 0.2 months from the start (2026-11-25) to the low (2026-11-30) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.6 weeks, 2026-11-25 to 2026-12-11 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 104 then 103 (first third = 100); +3.1% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 35.5% over 45 weeks (2025-12-19 → 2026-10-30) and has improved for 6 weeks since; still 9.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock +23.0%, the Nifty 500 +9.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +40.6% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Saucer with handle | 2026-01-01 | Handle forming for 13 sessions; pivot ₹155.00 is 16.5% above the last close ₹133.04 | no | clear uptrend, prior uptrend, saucer shallow, vs market, handle drop, wide loose, rs recovery |
| Base on top of base | 2026-11-25 | Second base forming for 13 sessions; pivot ₹155.00 is 16.5% above the last close ₹133.04 | no | clear uptrend, prior uptrend, short advance, second length, market new lows, consolidation, rs recovery |
| Double bottom | 2026-01-01 | Breakout on 2026-11-23 over the pivot ₹120.87 on volume +4677.3% vs normal; last close ₹133.04, +10.1% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, middle, wide loose, rs recovery |
| Cup with handle | 2026-06-18 | Breakout on 2026-08-21 over the pivot ₹111.45 on volume +1615.5% vs normal; last close ₹133.04, +19.4% from the pivot | no | clear uptrend, vs market, base length, upper half, above 10wk, handle drop, rs recovery, rs outperform |
| Double bottom | 2026-06-18 | Breakout on 2026-08-21 over the pivot ₹111.45 on volume +1615.5% vs normal; last close ₹133.04, +19.4% from the pivot | no | clear uptrend, vs market, base length, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
