# SUBROS — Subros Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 19 sessions; pivot ₹715.00 is 8.8% above the last close ₹657.00.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length, shakeout, upper half, rs recovery, rs outperform.

![weekly chart with the general market](../charts/SUBROS.png)

**The market around it.** It ranks 863 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -22.9%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2005-07-13 (21.4 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.34x the average day of the 10 weeks before them — lighter — week by week 0.37x → 0.37x → 0.22x (mixed), while the price went +2.0%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (248,308 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 90,973 | 0.37x | -1.4% |
| 2026-12-11 | 5 | 91,124 | 0.37x | +1.6% |
| 2026-12-15 (in progress) | 2 | 53,664 | 0.22x | +1.7% |
| **The 3 weeks** | 12 | 84,817 | **0.34x** | **+2.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹657.00 | ₹921.00 | ₹572.10 | 28.7% | ₹628.01 | ₹712.05 | 247,645 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹742.00 | 2026-09-23 | ₹742.00 |
| cup low −23% ₹572.10 | 2026-11-02 | ₹572.10 |
| Pivot | 2026-11-18 | ₹715.00 |
| Last close | 2026-12-15 | ₹657.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 38.9% under the year's high ₹1,213.70 (2025-09-29) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 19.3% from ₹622.10 (2026-03-30) to ₹742.00 (2026-09-23) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 4.6%; the stock's usual weekly range 7.7%); ranges 19.3%, 5.8%, 6.4%, 6.1%, 3.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 15.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-20); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 22.9% from the left peak ₹742.00 (2026-09-23) to the low ₹572.10 (2026-11-02) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 22.9% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.9% against the Nifty 500's 6.6% over the same weeks: 3.5x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 4 of the cup's 9 weekly closes (44.4%) in its lower third (≤ ₹628.73) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.7 months, 2026-09-23 to 2026-12-15 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 19 sessions (3.8 weeks) from 2026-11-18 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹629.90 on 2026-12-07, -1.6% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 48.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹629.90 against the base's midpoint ₹657.05 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹629.90 against the 10-week average ₹628.54 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 11.9% from the pivot ₹715.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹715.00 is 3.6% below the left peak ₹742.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 22.9% down from the top, 1.3 months from the start (2026-09-23) to the low (2026-11-02) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 11.4 weeks, 2026-09-23 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-10-30); 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 87 then 88 (first third = 100); -14.9% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 30.9% over 45 weeks (2026-01-02 → 2026-11-13) and has improved for 5 weeks since; still 27.5% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -11.7%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +4.1% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-18 | Right side of the W forming for 19 sessions; pivot ₹669.00 is 1.8% above the last close ₹657.00 | no | clear uptrend, prior uptrend, depth, vs market, base length, shakeout, upper half, consolidation, rs recovery, rs outperform |
| Flat base | 2026-11-18 | Flat base forming for 19 sessions; pivot ₹715.00 is 8.8% above the last close ₹657.00 | no | clear uptrend, prior uptrend, flat length, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-06-23 | Breakout on 2026-08-05 over the pivot ₹829.00 on volume -76.3% vs normal; last close ₹657.00, -20.7% from the pivot | no | clear uptrend, vs market, base length, breakout volume, consolidation, rs recovery, rs outperform |
| Cup with handle | 2026-05-08 | Breakout on 2026-06-22 over the pivot ₹757.85 on volume +18374.3% vs normal; last close ₹657.00, -13.3% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, shakeout, upper half, above 10wk, consolidation, rs recovery, rs outperform |
| Base on top of base | 2026-05-07 | Breakout on 2026-06-22 over the pivot ₹819.00 on volume +18374.3% vs normal; last close ₹657.00, -19.8% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, on top, market new lows, rs recovery, rs outperform |
| Cup with handle | 2026-02-11 | Breakout on 2026-05-07 over the pivot ₹799.90 on volume +91.9% vs normal; last close ₹657.00, -17.9% from the pivot — since fallen below the base's last low | no | clear uptrend, shakeout, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
