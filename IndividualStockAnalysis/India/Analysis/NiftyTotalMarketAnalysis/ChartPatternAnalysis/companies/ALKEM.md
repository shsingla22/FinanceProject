# ALKEM — Alkem Laboratories Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 20 sessions; pivot ₹5,475.00 is 7.7% above the last close ₹5,084.00.** Does not qualify — fails clear uptrend, prior uptrend, rounded, upper half, above 10wk, rs recovery, rs outperform.

![weekly chart with the general market](../charts/ALKEM.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -9.8%, Nifty 500 +2.0%, Nifty Midcap 150 +2.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2015-12-23 (11.0 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.06x the average day of the 10 weeks before them — about the same — week by week 1.15x → 1.06x → 0.88x (falling), while the price went -1.9%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (172,830 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 199,380 | 1.15x | -1.1% |
| 2026-12-04 | 5 | 183,414 | 1.06x | -0.1% |
| 2026-12-08 (in progress) | 2 | 151,866 | 0.88x | -0.8% |
| **The 3 weeks** | 11 | 183,484 | **1.06x** | **-1.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹5,084.00 | ₹5,933.50 | ₹4,811.00 | 14.3% | ₹5,133.15 | ₹5,324.77 | 167,658 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹5,882.50 | 2026-07-30 | ₹5,882.50 |
| cup low −18% ₹4,811.00 | 2026-10-22 | ₹4,811.00 |
| Pivot | 2026-11-09 | ₹5,475.00 |
| Last close | 2026-12-08 | ₹5,084.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 0.9% under the year's high ₹5,933.50 (2026-01-13); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 24.1% from ₹4,738.50 (2025-08-11) to ₹5,882.50 (2026-07-30) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 2.4%; the stock's usual weekly range 4.0%); ranges 7.3%, 3.1%, 2.9%, 4.4%, 2.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 59.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-11-13) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 18.2% from the left peak ₹5,882.50 (2026-07-30) to the low ₹4,811.00 (2026-10-22) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 18.2% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 18.2% against the Nifty 500's 9.2% over the same weeks: 2.0x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 5 of the cup's 16 weekly closes (31.2%) in its lower third (≤ ₹5,168.17) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.3 months, 2026-07-30 to 2026-12-08 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 20 sessions (4.0 weeks) from 2026-11-09 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹5,052.50 on 2026-11-23, 2.3% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 99.0% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹5,052.50 against the base's midpoint ₹5,346.75 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹5,052.50 against the 10-week average ₹5,155.35 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 7.7% from the pivot ₹5,475.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹5,475.00 is 6.9% below the left peak ₹5,882.50 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 18.2% down from the top, 2.8 months from the start (2026-07-30) to the low (2026-10-22) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 18.0 weeks, 2026-07-30 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-11-13); 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-09-11, 2026-10-16), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 102 then 94 (first third = 100); -14.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 17.7% over 37 weeks (2026-03-27 → 2026-12-08) and has improved for 0 weeks since; still 17.7% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -5.1%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -10.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-07-30 | Right side of the W forming for 90 sessions; pivot ₹5,475.00 is 7.7% above the last close ₹5,084.00 | no | clear uptrend, prior uptrend, vs market, upper half, above 10wk, rs recovery, rs outperform |
| Flat base | 2026-07-30 | Flat base forming for 90 sessions; pivot ₹5,882.50 is 15.7% above the last close ₹5,084.00 | no | clear uptrend, prior uptrend, flat depth, rs recovery, rs outperform |
| Base on top of base | 2026-11-09 | Second base forming for 20 sessions; pivot ₹5,475.00 is 7.7% above the last close ₹5,084.00 | no | clear uptrend, prior uptrend, market new lows, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-11-11 | Second base forming for 19 sessions; pivot ₹5,448.00 is 7.2% above the last close ₹5,084.00 | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-09-18 | Breakout on 2026-11-11 over the pivot ₹5,407.00 on volume +5.6% vs normal; last close ₹5,084.00, -6.0% from the pivot | no | clear uptrend, prior uptrend, depth, base length, second bottom, breakout volume, rs in base, rs outperform |
| Cup with handle | 2026-09-18 | Breakout on 2026-11-03 over the pivot ₹5,166.00 on volume -12.3% vs normal; last close ₹5,084.00, -1.6% from the pivot | no | clear uptrend, prior uptrend, depth, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume, rs in base, rs outperform |
| Cup with handle | 2026-02-11 | Breakout on 2026-07-30 over the pivot ₹5,789.00 on volume +94.4% vs normal; last close ₹5,084.00, -12.2% from the pivot — since fallen below the base's last low (another base of the same kind, from 2026-05-29, broke out the same day) | no | rounded, handle length, upper half, above 10wk, no wedge, rs outperform |
| Double bottom | 2026-02-11 | Breakout on 2026-07-30 over the pivot ₹5,789.00 on volume +94.4% vs normal; last close ₹5,084.00, -12.2% from the pivot — since fallen below the base's last low | no | second bottom, handle length, upper half, above 10wk, no wedge, rs outperform |
| Ascending base | 2026-02-27 | Breakout on 2026-07-30 over the pivot ₹5,789.00 on volume +94.4% vs normal; last close ₹5,084.00, -12.2% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | prior uptrend, three pullbacks, higher lows, market pullbacks, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
