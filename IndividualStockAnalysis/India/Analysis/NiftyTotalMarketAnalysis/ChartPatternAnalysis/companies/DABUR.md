# DABUR — Dabur India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 15 sessions; pivot ₹433.60 is 9.4% above the last close ₹396.35.** Does not qualify — fails clear uptrend, prior uptrend, upper half, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/DABUR.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -21.3%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1999-04-28 (27.6 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.89x the average day of the 10 weeks before them — about the same — week by week 1.40x → 0.57x → 0.43x (falling), while the price went -4.0%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (2,362,445 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 3,314,888 | 1.40x | -1.6% |
| 2026-12-11 | 5 | 1,339,711 | 0.57x | -1.2% |
| 2026-12-15 (in progress) | 2 | 1,014,600 | 0.43x | -1.2% |
| **The 3 weeks** | 12 | 2,108,516 | **0.89x** | **-4.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹396.35 | ₹534.00 | ₹354.30 | 25.8% | ₹388.63 | ₹402.93 | 2,318,549 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹456.00 | 2026-07-07 | ₹456.00 |
| cup low −22% ₹354.30 | 2026-10-27 | ₹354.30 |
| Pivot | 2026-11-25 | ₹433.60 |
| Last close | 2026-12-15 | ₹396.35 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 21.0% under the year's high ₹577.00 (2025-09-04) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 13.1% from ₹403.35 (2026-04-02) to ₹456.00 (2026-07-07) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 2.9%; the stock's usual weekly range 4.8%); ranges 9.6%, 3.6%, 5.5%, 2.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 52.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-27); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 22.3% from the left peak ₹456.00 (2026-07-07) to the low ₹354.30 (2026-10-27) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 22.3% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.3% against the Nifty 500's 10.0% over the same weeks: 2.2x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 11 of the cup's 21 weekly closes (52.4%) in its lower third (≤ ₹388.20) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 5.3 months, 2026-07-07 to 2026-12-15 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 15 sessions (3.0 weeks) from 2026-11-25 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹393.65 on 2026-12-11, 1.9% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 62.0% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹393.65 against the base's midpoint ₹405.15 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹393.65 against the 10-week average ₹387.67 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 9.2% from the pivot ₹433.60 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹433.60 is 4.9% below the left peak ₹456.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 22.3% down from the top, 3.7 months from the start (2026-07-07) to the low (2026-10-27) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 22.4 weeks, 2026-07-07 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-09-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 93 (first third = 100); -13.8% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 29.9% over 42 weeks (2026-01-23 → 2026-11-13) and has improved for 5 weeks since; still 28.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -7.6%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +0.5% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-25 | Second base forming for 15 sessions; pivot ₹433.60 is 9.4% above the last close ₹396.35 (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-11-04 | Breakout on 2026-11-25 over the pivot ₹403.00 on volume +762.3% vs normal; last close ₹396.35, -1.7% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-09-23 | Breakout on 2026-11-04 over the pivot ₹392.90 on volume +92.0% vs normal; last close ₹396.35, +0.9% from the pivot | no | clear uptrend, prior uptrend, depth, base length, second bottom, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-02-27 | Breakout on 2026-05-06 over the pivot ₹465.00 on volume +48.9% vs normal; last close ₹396.35, -14.8% from the pivot — since fallen below the base's last low | no | prior uptrend, base length, upper half, above 10wk, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
