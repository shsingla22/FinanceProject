# AMAGI — AMAGI MEDIA LABS LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 5 sessions; pivot ₹608.20 is 7.8% above the last close ₹564.20.** Does not qualify — fails clear uptrend, vs market, rounded, base length, upper half, above 10wk, rs recovery.

![weekly chart with the general market](../charts/AMAGI.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 531). Its size segment is the Nifty Microcap 250. Over the last year: the stock +62.0%, Nifty 500 +6.4%, Nifty Microcap 250 +22.3%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2026-01-21 (0.9 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.74x the average day of the 10 weeks before them — lighter — week by week 0.70x → 0.92x → 0.39x (mixed), while the price went -1.9%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (324,302 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 225,930 | 0.70x | +1.7% |
| 2026-12-04 | 5 | 298,573 | 0.92x | -3.1% |
| 2026-12-08 (in progress) | 2 | 125,000 | 0.39x | -0.4% |
| **The 3 weeks** | 11 | 240,598 | **0.74x** | **-1.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹564.20 | ₹727.40 | ₹310.20 | 22.4% | ₹561.08 | ₹548.53 | 296,312 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹611.75 | 2026-11-05 | ₹611.75 |
| cup low −13% ₹535.05 | 2026-11-11 | ₹535.05 |
| Pivot | 2026-12-02 | ₹608.20 |
| Last close | 2026-12-08 | ₹564.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 15.9% under the year's high ₹727.40 (2026-08-13) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 97.2% from ₹310.20 (2026-04-07) to ₹611.75 (2026-11-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 4 (range ≤ 6.4%; the stock's usual weekly range 10.7%); ranges 6.9%, 5.0%, 9.7%, 5.6% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 65.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 12.5% from the left peak ₹611.75 (2026-11-05) to the low ₹535.05 (2026-11-11) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 12.5% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 12.5% while the Nifty 500 did not fall at all over the same weeks | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 3 weekly closes (66.7%) in its lower third (≤ ₹560.62) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.1 months, 2026-11-05 to 2026-12-08 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-12-02 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹540.05 on 2026-12-08, 2.4% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 40.0% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹540.05 against the base's midpoint ₹573.40 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹540.05 against the 10-week average ₹561.08 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 11.2% from the pivot ₹608.20 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹608.20 is 0.6% below the left peak ₹611.75 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 12.5% down from the top, 0.2 months from the start (2026-11-05) to the low (2026-11-11) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.6 weeks, 2026-11-05 to 2026-12-08 — a square box (4–7 weeks, 12.5% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-11-08, 2026-12-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 103 then 100 (first third = 100); -2.4% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 16.9% over 15 weeks (2026-07-31 → 2026-11-13) and has improved for 4 weeks since; still 16.2% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +37.9%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -5.9% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-22 | Right side of the W forming for 53 sessions; pivot ₹611.75 is 8.4% above the last close ₹564.20 | no | clear uptrend, base length, upper half, above 10wk, no wedge, handle drop, rs in base, rs recovery |
| Double bottom | 2026-11-05 | Right side of the W forming for 23 sessions; pivot ₹608.20 is 7.8% above the last close ₹564.20 | no | clear uptrend, vs market, base length, rs recovery |
| Flat base | 2026-09-22 | Flat base forming for 53 sessions; pivot ₹611.75 is 8.4% above the last close ₹564.20 | no | clear uptrend, flat depth, rs in base, rs recovery |
| Base on top of base | 2026-06-22 | Breakout on 2026-07-16 over the pivot ₹595.00 on volume +39.1% vs normal; last close ₹564.20, -5.2% from the pivot | no | short advance, second length, market new lows, breakout volume, consolidation |
| Double bottom | 2026-05-06 | Breakout on 2026-06-17 over the pivot ₹438.80 on volume +1780.8% vs normal; last close ₹564.20, +28.6% from the pivot | no | vs market, base length, second bottom |
| Base on top of base | 2026-05-05 | Breakout on 2026-06-17 over the pivot ₹450.80 on volume +1780.8% vs normal; last close ₹564.20, +25.2% from the pivot (the same base also meets the flat base rules) | no | market new lows |
| Cup with handle | 2026-02-19 | Breakout on 2026-04-28 over the pivot ₹389.00 on volume +199.2% vs normal; last close ₹564.20, +45.0% from the pivot | no | rounded, base length, shakeout, upper half, above 10wk, no wedge |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
