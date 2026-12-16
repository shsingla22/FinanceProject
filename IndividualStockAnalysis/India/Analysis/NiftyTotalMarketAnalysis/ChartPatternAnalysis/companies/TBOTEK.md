# TBOTEK — TBO Tek Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 11 sessions; pivot ₹1,590.00 is 4.7% above the last close ₹1,518.20.** Does not qualify — fails depth, vs market, rounded, base length, upper half, above 10wk, rs recovery, rs outperform.

![weekly chart with the general market](../charts/TBOTEK.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -8.2%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2024-05-15 (2.6 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.34x the average day of the 10 weeks before them — lighter — week by week 0.47x → 0.24x → 0.27x (mixed), while the price went +2.9%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (202,060 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 94,231 | 0.47x | +1.7% |
| 2026-12-11 | 5 | 47,487 | 0.24x | +1.2% |
| 2026-12-15 (in progress) | 2 | 54,168 | 0.27x | -0.1% |
| **The 3 weeks** | 12 | 68,078 | **0.34x** | **+2.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,518.20 | ₹1,772.50 | ₹1,004.20 | 14.3% | ₹1,541.66 | ₹1,545.27 | 159,498 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,634.90 | 2026-11-13 | ₹1,634.90 |
| cup low −11% ₹1,461.50 | 2026-11-27 | ₹1,461.50 |
| Pivot | 2026-12-01 | ₹1,590.00 |
| Last close | 2026-12-15 | ₹1,518.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 7.8% under the year's high ₹1,772.50 (2026-10-07); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 62.8% from ₹1,004.20 (2026-03-23) to ₹1,634.90 (2026-11-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 4.5%; the stock's usual weekly range 7.5%); ranges 8.4%, 5.3%, 3.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 112.6% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 10.6% from the left peak ₹1,634.90 (2026-11-13) to the low ₹1,461.50 (2026-11-27) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 10.6% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 10.6% against the Nifty 500's 1.4% over the same weeks: 7.5x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 4 weekly closes (50.0%) in its lower third (≤ ₹1,519.30) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.1 months, 2026-11-13 to 2026-12-15 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 11 sessions (2.2 weeks) from 2026-12-01 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,487.40 on 2026-12-08, 1.6% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 22.0% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,487.40 against the base's midpoint ₹1,548.20 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,487.40 against the 10-week average ₹1,555.58 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 6.5% from the pivot ₹1,590.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,590.00 is 2.7% below the left peak ₹1,634.90 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 10.6% down from the top, 0.5 months from the start (2026-11-13) to the low (2026-11-27) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.4 weeks, 2026-11-13 to 2026-12-15 — a square box (4–7 weeks, 10.6% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 95 (first third = 100); -7.8% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 19.4% over 8 weeks (2026-10-01 → 2026-11-27) and has improved for 3 weeks since; still 18.0% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +4.6%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -5.3% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-10-07 | Right side of the W forming for 48 sessions; pivot ₹1,590.00 is 4.7% above the last close ₹1,518.20 | no | vs market, base length, upper half, above 10wk, rs in base, rs recovery, rs outperform |
| Flat base | 2026-08-31 | Flat base forming for 73 sessions; pivot ₹1,772.50 is 16.8% above the last close ₹1,518.20 | no | clear uptrend, flat depth, sideways, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-08-03 | Breakout on 2026-08-17 over the pivot ₹1,685.00 on volume -23.4% vs normal; last close ₹1,518.20, -9.9% from the pivot — since fallen below the base's last low | no | clear uptrend, second length, market new lows, breakout volume, consolidation |
| Base on top of base | 2026-07-02 | Breakout on 2026-08-03 over the pivot ₹1,569.00 on volume +294.5% vs normal; last close ₹1,518.20, -3.2% from the pivot (the same base also meets the flat base rules) | no | market new lows |
| Cup with handle | 2026-02-11 | Breakout on 2026-07-01 over the pivot ₹1,503.90 on volume +136.5% vs normal; last close ₹1,518.20, +1.0% from the pivot | no | vs market, rs recovery, rs outperform |
| Base on top of base | 2026-06-15 | Breakout on 2026-07-01 over the pivot ₹1,503.90 on volume +136.5% vs normal; last close ₹1,518.20, +1.0% from the pivot | no | clear uptrend, second length, market new lows, consolidation, rs in base, rs recovery, rs outperform |
| Flat base | 2026-04-17 | Breakout on 2026-06-12 over the pivot ₹1,315.00 on volume +68.6% vs normal; last close ₹1,518.20, +15.5% from the pivot | no | clear uptrend, three bottoms, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
