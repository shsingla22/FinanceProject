# GODREJIND — Godrej Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 5 sessions; pivot ₹1,116.20 is 1.6% above the last close ₹1,098.90.** Does not qualify — fails clear uptrend, vs market, base length, shakeout, upper half, rs recovery, rs outperform.

![weekly chart with the general market](../charts/GODREJIND.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +7.9%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2003-02-25 (23.8 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.59x the average day of the 10 weeks before them — lighter — week by week 0.45x → 0.75x → 0.53x (mixed), while the price went +4.9%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (428,273 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 191,787 | 0.45x | -0.8% |
| 2026-12-11 | 5 | 322,744 | 0.75x | +1.4% |
| 2026-12-15 (in progress) | 2 | 227,542 | 0.53x | +4.2% |
| **The 3 weeks** | 12 | 252,312 | **0.59x** | **+4.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,098.90 | ₹1,443.00 | ₹744.20 | 23.8% | ₹1,029.32 | ₹1,127.85 | 447,724 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,177.80 | 2026-11-13 | ₹1,177.80 |
| cup low −13% ₹1,020.00 | 2026-12-08 | ₹1,020.00 |
| Pivot | 2026-12-09 | ₹1,116.20 |
| Last close | 2026-12-15 | ₹1,098.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 18.4% under the year's high ₹1,443.00 (2026-07-10) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 58.3% from ₹744.20 (2026-03-30) to ₹1,177.80 (2026-11-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 4.6%; the stock's usual weekly range 7.7%); ranges 9.1%, 6.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 16.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 13.4% from the left peak ₹1,177.80 (2026-11-13) to the low ₹1,020.00 (2026-12-08) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 13.4% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 13.4% against the Nifty 500's 1.4% over the same weeks: 9.5x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 3 of the cup's 5 weekly closes (60.0%) in its lower third (≤ ₹1,072.60) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 1.1 months, 2026-11-13 to 2026-12-15 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-12-09 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,043.30 on 2026-12-14, -1.7% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 35.5% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,043.30 against the base's midpoint ₹1,098.90 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,043.30 against the 10-week average ₹1,024.57 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs rising | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 6.5% from the pivot ₹1,116.20 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,116.20 is 5.2% below the left peak ₹1,177.80 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 13.4% down from the top, 0.8 months from the start (2026-11-13) to the low (2026-12-08) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.4 weeks, 2026-11-13 to 2026-12-15 — a square box (4–7 weeks, 13.4% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-13), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 96 (first third = 100); -3.5% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 32.0% over 17 weeks (2026-07-10 → 2026-11-08) and has improved for 6 weeks since; still 25.2% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +2.5%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +9.9% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-13 | Right side of the W forming for 22 sessions; pivot ₹1,102.20 is 0.3% above the last close ₹1,098.90 | no | clear uptrend, vs market, base length, second bottom, rs recovery, rs outperform |
| Base on top of base | 2026-11-13 | Second base forming for 22 sessions; pivot ₹1,177.80 is 7.2% above the last close ₹1,098.90 (the same base also meets the flat base rules) | no | clear uptrend, market new lows, rs recovery, rs outperform |
| Flat base | 2026-10-15 | Breakout on 2026-11-13 over the pivot ₹1,105.90 on volume +3193.2% vs normal; last close ₹1,098.90, -0.6% from the pivot | no | clear uptrend, flat length, flat depth, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-05-08 | Breakout on 2026-07-10 over the pivot ₹1,220.00 on volume +573.2% vs normal; last close ₹1,098.90, -9.9% from the pivot | no | clear uptrend, vs market, base length, second bottom, rs recovery |
| Base on top of base | 2026-05-07 | Breakout on 2026-07-10 over the pivot ₹1,260.65 on volume +573.2% vs normal; last close ₹1,098.90, -12.8% from the pivot | no | clear uptrend, market new lows, rs recovery |
| Ascending base | 2026-04-01 | Breakout on 2026-07-10 over the pivot ₹1,226.85 on volume +573.2% vs normal; last close ₹1,098.90, -10.4% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks, rs recovery |
| Cup with handle | 2026-02-19 | Breakout on 2026-05-07 over the pivot ₹1,043.40 on volume +731.3% vs normal; last close ₹1,098.90, +5.3% from the pivot | no | clear uptrend, base length, shakeout, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
