# SKYGOLD — SKY GOLD AND DIAMONDS Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 5 sessions; pivot ₹974.60 is 6.9% above the last close ₹911.70.** Does not qualify — fails vs market, rounded, base length, shakeout, upper half, above 10wk, consolidation, rs recovery.

![weekly chart with the general market](../charts/SKYGOLD.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +166.2%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2023-01-06 (3.9 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.75x the average day of the 10 weeks before them — about the same — week by week 0.73x → 0.83x → 0.61x (mixed), while the price went +4.2%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,770,098 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 1,284,567 | 0.73x | -4.2% |
| 2026-12-04 | 5 | 1,476,621 | 0.83x | +6.6% |
| 2026-12-08 (in progress) | 2 | 1,083,132 | 0.61x | +2.0% |
| **The 3 weeks** | 11 | 1,335,240 | **0.75x** | **+4.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹911.70 | ₹1,083.95 | ₹285.00 | 15.9% | ₹941.35 | ₹755.25 | 1,839,734 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,078.00 | 2026-11-12 | ₹1,078.00 |
| cup low −27% ₹791.20 | 2026-11-25 | ₹791.20 |
| Pivot | 2026-12-02 | ₹974.60 |
| Last close | 2026-12-08 | ₹911.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 0.5% under the year's high ₹1,083.95 (2026-10-21); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 278.2% from ₹285.00 (2026-02-01) to ₹1,078.00 (2026-11-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 5.7%; the stock's usual weekly range 9.5%); ranges 14.7%, 7.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 82.7% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 26.6% from the left peak ₹1,078.00 (2026-11-12) to the low ₹791.20 (2026-11-25) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 26.6% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 26.6% against the Nifty 500's 1.4% over the same weeks: 18.8x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 4 weekly closes (50.0%) in its lower third (≤ ₹886.80) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.9 months, 2026-11-12 to 2026-12-08 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-12-02 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹873.65 on 2026-12-04, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 32.3% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹873.65 against the base's midpoint ₹934.60 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹873.65 against the 10-week average ₹931.24 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 10.4% from the pivot ₹974.60 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹974.60 is 9.6% below the left peak ₹1,078.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 26.6% down from the top, 0.4 months from the start (2026-11-12) to the low (2026-11-25) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.6 weeks, 2026-11-12 to 2026-12-08 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 91 then 95 (first third = 100); -12.8% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 28.3% over 5 weeks (2026-10-23 → 2026-11-27) and has improved for 2 weeks since; still 23.2% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +85.2%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -6.9% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-10-16 | Second base forming for 36 sessions; pivot ₹1,083.95 is 18.9% above the last close ₹911.70 | no | short advance, on top, market new lows, rs in base, rs recovery |
| Flat base | 2026-08-26 | Breakout on 2026-10-09 over the pivot ₹901.80 on volume +91.4% vs normal; last close ₹911.70, +1.1% from the pivot | no | flat depth |
| Cup with handle | 2026-08-26 | Breakout on 2026-10-06 over the pivot ₹851.95 on volume +284.1% vs normal; last close ₹911.70, +7.0% from the pivot | no | vs market, rounded, base length, upper half, no wedge, consolidation |
| Base on top of base | 2026-07-20 | Breakout on 2026-08-03 over the pivot ₹689.90 on volume -24.4% vs normal; last close ₹911.70, +32.1% from the pivot | no | short advance, second length, market new lows, breakout volume, consolidation |
| Flat base | 2026-06-04 | Breakout on 2026-07-09 over the pivot ₹605.25 on volume +96.1% vs normal; last close ₹911.70, +50.6% from the pivot | no | flat length, flat depth, consolidation |
| Ascending base | 2026-05-29 | Breakout on 2026-07-09 over the pivot ₹589.00 on volume +96.1% vs normal; last close ₹911.70, +54.8% from the pivot | no | three pullbacks, higher lows, market pullbacks |
| Double bottom | 2026-06-04 | Breakout on 2026-07-02 over the pivot ₹545.75 on volume +53.7% vs normal; last close ₹911.70, +67.1% from the pivot | no | vs market, base length, consolidation |
| Ascending base | 2026-03-25 | Breakout on 2026-06-02 over the pivot ₹549.90 on volume +138.2% vs normal; last close ₹911.70, +65.8% from the pivot | no | clear uptrend, three pullbacks, market pullbacks |
| Base on top of base | 2025-10-23 | Breakout on 2026-04-15 over the pivot ₹399.70 on volume +56.7% vs normal; last close ₹911.70, +128.1% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, short advance |
| Double bottom | 2026-02-19 | Breakout on 2026-04-06 over the pivot ₹356.85 on volume +7.7% vs normal; last close ₹911.70, +155.5% from the pivot | no | clear uptrend, base length, breakout volume, consolidation |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
