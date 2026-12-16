# SUDARSCHEM — Sudarshan Chemical Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 22 sessions; pivot ₹1,191.00 is 8.8% above the last close ₹1,094.20.** Does not qualify — fails vs market, base length, upper half, above 10wk, rs in base, rs recovery.

![weekly chart with the general market](../charts/SUDARSCHEM.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +11.7%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-05-25 (31.6 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.03x the average day of the 10 weeks before them — about the same — week by week 1.60x → 0.67x → 0.54x (falling), while the price went +1.8%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (198,747 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 317,099 | 1.60x | +3.1% |
| 2026-12-11 | 5 | 132,600 | 0.67x | -0.4% |
| 2026-12-15 (in progress) | 2 | 106,992 | 0.54x | -0.9% |
| **The 3 weeks** | 12 | 205,206 | **1.03x** | **+1.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,094.20 | ₹1,347.00 | ₹726.40 | 18.8% | ₹1,090.88 | ₹1,083.80 | 202,198 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,302.80 | 2026-10-07 | ₹1,302.80 |
| cup low −24% ₹988.50 | 2026-10-30 | ₹988.50 |
| Pivot | 2026-11-13 | ₹1,191.00 |
| Last close | 2026-12-15 | ₹1,094.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 7.4% under the year's high ₹1,406.20 (2025-09-29); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 79.4% from ₹726.40 (2026-03-30) to ₹1,302.80 (2026-10-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 4.3%; the stock's usual weekly range 7.1%); ranges 13.4%, 4.2%, 9.3%, 8.0%, 7.4%, 3.6% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 56.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 24.1% from the left peak ₹1,302.80 (2026-10-07) to the low ₹988.50 (2026-10-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 24.1% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 24.1% against the Nifty 500's 3.8% over the same weeks: 6.4x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 3 of the cup's 6 weekly closes (50.0%) in its lower third (≤ ₹1,093.27) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.3 months, 2026-10-07 to 2026-12-15 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 22 sessions (4.4 weeks) from 2026-11-13 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,049.90 on 2026-12-04, 6.8% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 36.4% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,049.90 against the base's midpoint ₹1,145.65 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,049.90 against the 10-week average ₹1,111.90 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 11.8% from the pivot ₹1,191.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,191.00 is 8.6% below the left peak ₹1,302.80 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 24.1% down from the top, 0.8 months from the start (2026-10-07) to the low (2026-10-30) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 9.6 weeks, 2026-10-07 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 92 (first third = 100); -15.3% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 21.0% over 8 weeks (2026-10-01 → 2026-11-27) and has improved for 3 weeks since; still 20.4% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +21.8%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +0.7% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-13 | Right side of the W forming for 22 sessions; pivot ₹1,170.80 is 7.0% above the last close ₹1,094.20 | no | clear uptrend, depth, vs market, base length, rs in base, rs recovery |
| Base on top of base | 2026-08-31 | Second base forming for 73 sessions; pivot ₹1,347.00 is 23.1% above the last close ₹1,094.20 | no | clear uptrend, rs in base, rs recovery |
| Ascending base | 2026-10-29 | Ascending base forming for 33 sessions; pivot ₹1,191.00 is 8.8% above the last close ₹1,094.20 (the same base also meets the flat base rules) | no | clear uptrend, three pullbacks, market pullbacks, rs in base, rs recovery |
| Base on top of base | 2026-07-14 | Breakout on 2026-08-06 over the pivot ₹1,096.00 on volume +87.3% vs normal; last close ₹1,094.20, -0.2% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery |
| Flat base | 2026-06-18 | Breakout on 2026-07-10 over the pivot ₹954.90 on volume +124.9% vs normal; last close ₹1,094.20, +14.6% from the pivot | no | clear uptrend, prior uptrend, flat length, consolidation, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
