# PILANIINVS — PILANI INV & IND COR LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 11 sessions; pivot ₹4,500.00 is 12.6% above the last close ₹3,995.70.** Does not qualify — fails clear uptrend, prior uptrend, upper half, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/PILANIINVS.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 886). It ranks 886 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -22.2%, Nifty 500 +1.5%, Nifty Microcap 250 +11.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2015-12-08 (11.0 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 4.85x the average day of the 10 weeks before them — heavier — week by week 9.91x → 0.82x → 2.28x (mixed), while the price went +2.4%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,815 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 17,990 | 9.91x | +6.0% |
| 2026-12-11 | 5 | 1,488 | 0.82x | -1.2% |
| 2026-12-15 (in progress) | 2 | 4,136 | 2.28x | -2.2% |
| **The 3 weeks** | 12 | 8,805 | **4.85x** | **+2.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,995.70 | ₹5,450.00 | ₹3,672.10 | 26.7% | ₹3,979.04 | ₹4,185.15 | 3,481 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹4,750.00 | 2026-08-13 | ₹4,750.00 |
| cup low −23% ₹3,672.10 | 2026-10-26 | ₹3,672.10 |
| Pivot | 2026-12-01 | ₹4,500.00 |
| Last close | 2026-12-15 | ₹3,995.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 20.6% under the year's high ₹5,980.00 (2025-10-23) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 16.1% from ₹4,092.20 (2026-03-30) to ₹4,750.00 (2026-08-13) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 3.3%; the stock's usual weekly range 5.5%); ranges 10.5%, 3.9%, 6.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-16) traded 27.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 22.7% from the left peak ₹4,750.00 (2026-08-13) to the low ₹3,672.10 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 22.7% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.7% against the Nifty 500's 9.4% over the same weeks: 2.4x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 9 of the cup's 17 weekly closes (52.9%) in its lower third (≤ ₹4,031.40) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 4.1 months, 2026-08-13 to 2026-12-15 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 11 sessions (2.2 weeks) from 2026-12-01 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹3,985.10 on 2026-12-15, 6.5% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 47.9% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹3,985.10 against the base's midpoint ₹4,211.05 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹3,985.10 against the 10-week average ₹3,979.04 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 11.4% from the pivot ₹4,500.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹4,500.00 is 5.3% below the left peak ₹4,750.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 22.7% down from the top, 2.4 months from the start (2026-08-13) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 16.6 weeks, 2026-08-13 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-09-11); 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-01), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | a head-and-shoulders bottom: shoulders 2026-10-01 ₹3,865.00 and 2026-11-16 ₹3,846.00, head 2026-10-26 ₹3,672.10 | ❌ **fail** |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 91 (first third = 100); -14.3% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 27.8% over 48 weeks (2025-12-26 → 2026-11-27) and has improved for 3 weeks since; still 26.8% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -5.1%, the Nifty 500 +9.4% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -3.3% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-30 | Second base forming for 12 sessions; pivot ₹4,500.00 is 12.6% above the last close ₹3,995.70 | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-10-08 | Breakout on 2026-11-30 over the pivot ₹4,189.00 on volume +3355.3% vs normal; last close ₹3,995.70, -4.6% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-08-13 | Breakout on 2026-11-30 over the pivot ₹4,303.90 on volume +3355.3% vs normal; last close ₹3,995.70, -7.2% from the pivot | no | clear uptrend, prior uptrend, vs market, second bottom, handle length, upper half, above 10wk, handle drop, rs in base, rs recovery, rs outperform |
| Flat base | 2026-10-08 | Breakout on 2026-11-30 over the pivot ₹4,189.00 on volume +3355.3% vs normal; last close ₹3,995.70, -4.6% from the pivot | no | clear uptrend, prior uptrend, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-04-15 | Breakout on 2026-08-13 over the pivot ₹4,520.00 on volume +794.6% vs normal; last close ₹3,995.70, -11.6% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, upper half, above 10wk, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-02-10 | Breakout on 2026-03-18 over the pivot ₹4,725.00 on volume +447.6% vs normal; last close ₹3,995.70, -15.4% from the pivot | no | clear uptrend, base length, second bottom, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
