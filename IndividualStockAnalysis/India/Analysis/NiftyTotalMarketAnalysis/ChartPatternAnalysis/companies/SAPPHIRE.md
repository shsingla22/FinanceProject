# SAPPHIRE — Sapphire Foods India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 5 sessions; pivot ₹214.78 is 4.4% above the last close ₹205.76.** Does not qualify — fails clear uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, consolidation, rs in base.

![weekly chart with the general market](../charts/SAPPHIRE.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -16.6%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2021-11-18 (5.1 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.69x the average day of the 10 weeks before them — lighter — week by week 1.14x → 0.51x → 0.22x (falling), while the price went +5.1%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (681,113 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 775,723 | 1.14x | +4.1% |
| 2026-12-04 | 5 | 346,722 | 0.51x | -0.1% |
| 2026-12-08 (in progress) | 2 | 150,173 | 0.22x | +1.0% |
| **The 3 weeks** | 11 | 466,986 | **0.69x** | **+5.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹205.76 | ₹265.40 | ₹139.91 | 22.5% | ₹202.88 | ₹202.36 | 585,403 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹221.42 | 2026-11-11 | ₹221.42 |
| cup low −14% ₹190.39 | 2026-11-25 | ₹190.39 |
| Pivot | 2026-12-02 | ₹214.78 |
| Last close | 2026-12-08 | ₹205.76 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 23.1% under the year's high ₹287.95 (2025-11-04) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 58.3% from ₹139.91 (2026-04-02) to ₹221.42 (2026-11-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 5.2%; the stock's usual weekly range 8.7%); ranges 10.1%, 8.5%, 4.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-20) traded 64.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 14.0% from the left peak ₹221.42 (2026-11-11) to the low ₹190.39 (2026-11-25) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 14.0% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.0% against the Nifty 500's 1.4% over the same weeks: 9.9x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 1 of the cup's 3 weekly closes (33.3%) in its lower third (≤ ₹200.73) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.9 months, 2026-11-11 to 2026-12-08 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-12-02 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹197.41 on 2026-12-04, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 32.3% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹197.41 against the base's midpoint ₹205.90 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹197.41 against the 10-week average ₹203.28 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 8.1% from the pivot ₹214.78 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹214.78 is 3.0% below the left peak ₹221.42 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.0% down from the top, 0.5 months from the start (2026-11-11) to the low (2026-11-25) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.8 weeks, 2026-11-11 to 2026-12-08 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 99 (first third = 100); -5.5% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 30.6% over 14 weeks (2025-12-26 → 2026-04-02) and has improved for 36 weeks since; still 20.0% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +16.1%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -6.8% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-11 | Right side of the W forming for 19 sessions; pivot ₹214.78 is 4.4% above the last close ₹205.76 | no | clear uptrend, depth, vs market, base length, consolidation, rs in base |
| Flat base | 2026-11-11 | Flat base forming for 19 sessions; pivot ₹221.42 is 7.6% above the last close ₹205.76 | no | clear uptrend, flat length, consolidation, rs in base |
| Base on top of base | 2026-08-20 | Second base forming for 75 sessions; pivot ₹258.78 is 25.8% above the last close ₹205.76 | no | clear uptrend, short advance, rs in base |
| Saucer with handle | 2026-01-01 | Breakout on 2026-08-20 over the pivot ₹240.27 on volume -7.5% vs normal; last close ₹205.76, -14.4% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, saucer shallow, vs market, breakout volume, rs recovery |
| Base on top of base | 2026-06-22 | Breakout on 2026-08-07 over the pivot ₹205.10 on volume +1004.6% vs normal; last close ₹205.76, +0.3% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows, rs recovery |
| Ascending base | 2026-06-04 | Breakout on 2026-08-05 over the pivot ₹199.00 on volume +726.6% vs normal; last close ₹205.76, +3.4% from the pivot | no | clear uptrend, three pullbacks, market pullbacks, rs recovery |
| Double bottom | 2026-06-22 | Breakout on 2026-07-29 over the pivot ₹190.00 on volume +73.2% vs normal; last close ₹205.76, +8.3% from the pivot | no | clear uptrend, depth, vs market, base length, rs recovery, rs outperform |
| Flat base | 2026-05-26 | Breakout on 2026-06-19 over the pivot ₹187.06 on volume -47.7% vs normal; last close ₹205.76, +10.0% from the pivot | no | clear uptrend, flat length, breakout volume, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
