# PATELENG — PATEL ENGINEERING LTD.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 8 sessions; pivot ₹27.13 is 11.0% above the last close ₹24.44.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/PATELENG.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,057). It ranks 1,057 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -28.9%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2005-02-24 (21.8 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 4.11x the average day of the 10 weeks before them — heavier — week by week 9.73x → 1.01x → 0.65x (falling), while the price went +2.2%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (2,663,141 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 25,907,222 | 9.73x | +8.1% |
| 2026-12-04 | 5 | 2,680,191 | 1.01x | -5.2% |
| 2026-12-08 (in progress) | 2 | 1,730,202 | 0.65x | -0.3% |
| **The 3 weeks** | 11 | 10,953,659 | **4.11x** | **+2.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹24.44 | ₹35.95 | ₹22.00 | 32.0% | ₹24.49 | ₹27.17 | 4,329,144 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹28.07 | 2026-09-24 | ₹28.07 |
| cup low −22% ₹22.00 | 2026-10-23 | ₹22.00 |
| Pivot | 2026-11-27 | ₹27.13 |
| Last close | 2026-12-08 | ₹24.44 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 34.4% under the year's high ₹42.77 (2025-09-19) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 27.6% from ₹22.00 (2026-03-30) to ₹28.07 (2026-09-24) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.8%; the stock's usual weekly range 8.1%); ranges 12.6%, 7.2%, 8.4%, 16.4%, 6.2%, 2.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 47.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-27); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 21.6% from the left peak ₹28.07 (2026-09-24) to the low ₹22.00 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 21.6% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 21.6% against the Nifty 500's 5.2% over the same weeks: 4.2x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 7 weekly closes (28.6%) in its lower third (≤ ₹24.02) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.5 months, 2026-09-24 to 2026-12-08 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 8 sessions (1.6 weeks) from 2026-11-27 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹24.30 on 2026-12-07, 1.1% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 70.8% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹24.30 against the base's midpoint ₹25.04 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹24.30 against the 10-week average ₹24.50 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 10.4% from the pivot ₹27.13 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹27.13 is 3.3% below the left peak ₹28.07 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 21.6% down from the top, 1.0 months from the start (2026-09-24) to the low (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 10.2 weeks, 2026-09-24 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23, 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 92 then 88 (first third = 100); -17.6% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 32.2% over 21 weeks (2026-06-25 → 2026-11-20) and has improved for 3 weeks since; still 31.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -7.1%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -4.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2025-11-27 | Right side of the W forming for 255 sessions; pivot ₹35.95 is 47.1% above the last close ₹24.44 | no | clear uptrend, prior uptrend, vs market, base length, wide loose, rs recovery, rs outperform |
| Cup with handle | 2026-02-10 | Breakout on 2026-06-17 over the pivot ₹29.60 on volume +548.9% vs normal; last close ₹24.44, -17.4% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, handle length, upper half, above 10wk, handle drop, rs recovery, rs outperform |
| Flat base | 2026-04-29 | Breakout on 2026-06-17 over the pivot ₹29.60 on volume +548.9% vs normal; last close ₹24.44, -17.4% from the pivot — since fallen below the base's last low | no | clear uptrend, flat depth, rs recovery, rs outperform |
| Cup with handle | 2026-04-29 | Breakout on 2026-06-16 over the pivot ₹28.30 on volume +202.3% vs normal; last close ₹24.44, -13.6% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, no wedge, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-04-29 | Breakout on 2026-06-16 over the pivot ₹28.30 on volume +202.3% vs normal; last close ₹24.44, -13.6% from the pivot | no | clear uptrend, vs market, base length, second bottom, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
