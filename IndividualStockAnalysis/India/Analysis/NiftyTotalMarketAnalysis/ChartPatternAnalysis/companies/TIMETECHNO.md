# TIMETECHNO — Time Technoplast Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 10 sessions; pivot ₹218.60 is 11.4% above the last close ₹196.19.** Does not qualify — fails clear uptrend, vs market, rounded, handle drop, rs recovery.

![weekly chart with the general market](../charts/TIMETECHNO.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +6.3%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2007-06-13 (19.5 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.24x the average day of the 10 weeks before them — about the same — week by week 1.70x → 0.87x → 1.04x (mixed), while the price went -2.0%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (2,880,277 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 4,883,184 | 1.70x | +2.8% |
| 2026-12-11 | 5 | 2,502,766 | 0.87x | -2.0% |
| 2026-12-15 (in progress) | 2 | 2,989,504 | 1.04x | -2.7% |
| **The 3 weeks** | 12 | 3,575,730 | **1.24x** | **-2.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹196.19 | ₹218.60 | ₹153.60 | 10.2% | ₹185.86 | ₹185.75 | 3,003,655 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹217.19 | 2026-07-29 | ₹217.19 |
| cup low −29% ₹153.60 | 2026-10-26 | ₹153.60 |
| Pivot | 2026-12-02 | ₹218.60 |
| Last close | 2026-12-15 | ₹196.19 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 12.8% under the year's high ₹249.15 (2025-09-23) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 41.0% from ₹154.00 (2026-03-23) to ₹217.19 (2026-07-29) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.4%; the stock's usual weekly range 7.3%); ranges 15.1%, 4.7%, 7.9%, 8.3%, 9.5%, 5.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 36.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-13, 2026-12-04); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 29.3% from the left peak ₹217.19 (2026-07-29) to the low ₹153.60 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 29.3% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 29.3% against the Nifty 500's 10.0% over the same weeks: 2.9x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 16 weekly closes (12.5%) in its lower third (≤ ₹174.80) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.6 months, 2026-07-29 to 2026-12-15 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 10 sessions (2.0 weeks) from 2026-12-02 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹188.66 on 2026-12-11, 7.7% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 56.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹188.66 against the base's midpoint ₹185.39 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹188.66 against the 10-week average ₹183.87 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 13.7% from the pivot ₹218.60 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹218.60 is -0.6% ABOVE the left peak ₹217.19 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 29.3% down from the top, 2.9 months from the start (2026-07-29) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 19.2 weeks, 2026-07-29 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 99 (first third = 100); -8.8% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 18.4% over 13 weeks (2026-07-31 → 2026-10-30) and has improved for 7 weeks since; still 8.8% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +10.6%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +7.1% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-11 | Breakout on 2026-11-30 over the pivot ₹206.10 on volume +211.6% vs normal; last close ₹196.19, -4.8% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery |
| Flat base | 2026-09-30 | Breakout on 2026-11-11 over the pivot ₹189.90 on volume +196.8% vs normal; last close ₹196.19, +3.3% from the pivot | no | clear uptrend, prior uptrend, flat depth, rs recovery, rs outperform |
| Base on top of base | 2026-04-16 | Breakout on 2026-07-17 over the pivot ₹204.00 on volume +120.9% vs normal; last close ₹196.19, -3.8% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, on top, market new lows, rs recovery |
| Double bottom | 2026-04-20 | Breakout on 2026-07-13 over the pivot ₹185.70 on volume +55.1% vs normal; last close ₹196.19, +5.6% from the pivot | no | clear uptrend, vs market, upper half, above 10wk, rs recovery, rs outperform |
| Double bottom | 2026-02-13 | Breakout on 2026-04-10 over the pivot ₹180.70 on volume +41.9% vs normal; last close ₹196.19, +8.6% from the pivot | no | clear uptrend, base length, second bottom, rs recovery, rs outperform |
| Flat base | 2026-01-02 | Breakout on 2026-02-10 over the pivot ₹199.40 on volume +64.5% vs normal; last close ₹196.19, -1.6% from the pivot | no | clear uptrend, flat depth, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
