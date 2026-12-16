# MASTEK — Mastek Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 5 sessions; pivot ₹1,677.60 is 5.1% above the last close ₹1,595.60.** Does not qualify — fails clear uptrend, vs market, base length, shakeout, upper half, above 10wk, rs recovery, rs outperform.

![weekly chart with the general market](../charts/MASTEK.png)

**The market around it.** It ranks 844 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -27.2%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-05-10 (31.6 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.55x the average day of the 10 weeks before them — heavier — week by week 0.33x → 3.15x → 0.59x (mixed), while the price went +8.2%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (105,749 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 34,978 | 0.33x | -1.6% |
| 2026-12-11 | 5 | 332,730 | 3.15x | +7.4% |
| 2026-12-15 (in progress) | 2 | 62,143 | 0.59x | +2.4% |
| **The 3 weeks** | 12 | 163,569 | **1.55x** | **+8.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,595.60 | ₹2,243.00 | ₹1,334.20 | 28.9% | ₹1,554.60 | ₹1,643.58 | 123,478 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,888.00 | 2026-10-21 | ₹1,888.00 |
| cup low −25% ₹1,411.00 | 2026-10-30 | ₹1,411.00 |
| Pivot | 2026-12-09 | ₹1,677.60 |
| Last close | 2026-12-15 | ₹1,595.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 20.3% under the year's high ₹2,369.00 (2025-11-17) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 41.5% from ₹1,334.20 (2026-03-30) to ₹1,888.00 (2026-10-21) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 4.4%; the stock's usual weekly range 7.3%); ranges 14.6%, 4.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-04) traded 28.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-11); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 25.3% from the left peak ₹1,888.00 (2026-10-21) to the low ₹1,411.00 (2026-10-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 25.3% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 25.3% against the Nifty 500's 1.9% over the same weeks: 13.4x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 7 of the cup's 8 weekly closes (87.5%) in its lower third (≤ ₹1,570.00) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 1.8 months, 2026-10-21 to 2026-12-15 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-12-09 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,542.00 on 2026-12-14, -2.6% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 78.4% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,542.00 against the base's midpoint ₹1,649.50 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,542.00 against the 10-week average ₹1,552.96 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs rising | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 8.1% from the pivot ₹1,677.60 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,677.60 is 11.1% below the left peak ₹1,888.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 25.3% down from the top, 0.3 months from the start (2026-10-21) to the low (2026-10-30) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 7.8 weeks, 2026-10-21 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-30), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 88 then 90 (first third = 100); -19.8% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 33.7% over 47 weeks (2025-12-26 → 2026-11-20) and has improved for 4 weeks since; still 26.9% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -1.3%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +4.0% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-16 | Breakout on 2026-12-09 over the pivot ₹1,541.30 on volume +1125.6% vs normal; last close ₹1,595.60, +3.5% from the pivot | no | clear uptrend, prior uptrend, flat length, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-07-30 | Breakout on 2026-10-15 over the pivot ₹1,743.00 on volume -50.4% vs normal; last close ₹1,595.60, -8.5% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume, rs in base |
| Cup with handle | 2026-04-22 | Breakout on 2026-07-28 over the pivot ₹1,799.00 on volume +734.0% vs normal; last close ₹1,595.60, -11.3% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, upper half, above 10wk, rs recovery, rs outperform |
| Double bottom | 2026-04-22 | Breakout on 2026-07-28 over the pivot ₹1,799.00 on volume +734.0% vs normal; last close ₹1,595.60, -11.3% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, second bottom, upper half, above 10wk, rs recovery, rs outperform |
| Base on top of base | 2026-07-13 | Breakout on 2026-07-28 over the pivot ₹1,799.00 on volume +734.0% vs normal; last close ₹1,595.60, -11.3% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-06-02 | Breakout on 2026-07-13 over the pivot ₹1,685.00 on volume +240.5% vs normal; last close ₹1,595.60, -5.3% from the pivot | no | clear uptrend, vs market, base length, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
