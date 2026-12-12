# UBL — United Breweries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 32 sessions; pivot ₹1,317.40 is 1.0% above the last close ₹1,304.60.** Does not qualify — fails clear uptrend, prior uptrend, rounded, handle length, shakeout, upper half, above 10wk, no wedge, handle drop, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/UBL.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -22.5%, Nifty 500 +1.6%, Nifty Smallcap 250 +9.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2008-07-28 (18.4 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.69x the average day of the 10 weeks before them — lighter — week by week 0.39x → 0.28x → 1.35x (mixed), while the price went +4.8%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (338,721 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 131,001 | 0.39x | +2.5% |
| 2026-12-04 | 5 | 94,281 | 0.28x | -0.3% |
| 2026-12-11 | 5 | 456,899 | 1.35x | +2.5% |
| **The 3 weeks** | 14 | 234,278 | **0.69x** | **+4.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,304.60 | ₹1,779.10 | ₹1,128.60 | 26.7% | ₹1,220.80 | ₹1,290.32 | 356,089 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,464.00 | 2026-08-03 | ₹1,464.00 |
| cup low −23% ₹1,128.60 | 2026-10-26 | ₹1,128.60 |
| Pivot | 2026-10-28 | ₹1,317.40 |
| Last close | 2026-12-11 | ₹1,304.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 28.3% under the year's high ₹2,042.00 (2025-07-28) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 14.7% from ₹1,276.00 (2026-06-02) to ₹1,464.00 (2026-08-03) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 2.5%; the stock's usual weekly range 4.2%); ranges 6.4%, 5.0%, 8.1%, 4.3%, 3.4%, 4.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-09) traded 31.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 22.9% from the left peak ₹1,464.00 (2026-08-03) to the low ₹1,128.60 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 22.9% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.9% against the Nifty 500's 10.0% over the same weeks: 2.3x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 5 of the cup's 13 weekly closes (38.5%) in its lower third (≤ ₹1,240.40) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.3 months, 2026-08-03 to 2026-12-11 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 32 sessions (6.4 weeks) from 2026-10-28 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹1,155.00 on 2026-10-30, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 43.9% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,155.00 against the base's midpoint ₹1,296.30 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,155.00 against the 10-week average ₹1,225.39 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 12.3% from the pivot ₹1,317.40 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,317.40 is 10.0% below the left peak ₹1,464.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 22.9% down from the top, 2.8 months from the start (2026-08-03) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 18.2 weeks, 2026-08-03 to 2026-12-11 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-09-11); 2 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-09-25), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 92 (first third = 100); -8.8% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 34.5% over 35 weeks (2026-03-06 → 2026-11-08) and has improved for 5 weeks since; still 31.1% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock -1.2%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -0.1% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-10-28 | Flat base forming for 32 sessions; pivot ₹1,317.40 is 1.0% above the last close ₹1,304.60 | no | clear uptrend, prior uptrend, rs recovery, rs outperform |
| Base on top of base | 2026-11-19 | Breakout on 2026-12-10 over the pivot ₹1,297.80 on volume +292.8% vs normal; last close ₹1,304.60, +0.5% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery, rs outperform |
| Cup with handle | 2026-10-28 | Breakout on 2026-11-19 over the pivot ₹1,246.40 on volume -17.3% vs normal; last close ₹1,304.60, +4.7% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, breakout volume, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-10-28 | Breakout on 2026-11-19 over the pivot ₹1,246.40 on volume -17.3% vs normal; last close ₹1,304.60, +4.7% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, breakout volume, consolidation, rs recovery, rs outperform |
| Flat base | 2026-06-15 | Breakout on 2026-07-21 over the pivot ₹1,384.00 on volume +170.2% vs normal; last close ₹1,304.60, -5.7% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, rs recovery, rs outperform |
| Flat base | 2026-02-11 | Breakout on 2026-03-06 over the pivot ₹1,661.40 on volume +774.9% vs normal; last close ₹1,304.60, -21.5% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat length, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
