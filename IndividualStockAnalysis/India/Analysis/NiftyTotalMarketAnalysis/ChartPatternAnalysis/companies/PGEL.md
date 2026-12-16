# PGEL — PG Electroplast Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 16 sessions; pivot ₹600.55 is 5.4% above the last close ₹570.00.** Does not qualify — fails clear uptrend, vs market, rounded, upper half, above 10wk.

![weekly chart with the general market](../charts/PGEL.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +2.4%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2011-09-26 (15.2 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.74x the average day of the 10 weeks before them — lighter — week by week 0.82x → 0.56x → 0.99x (mixed), while the price went -0.2%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,698,004 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 1,390,210 | 0.82x | -0.5% |
| 2026-12-11 | 5 | 950,178 | 0.56x | -3.2% |
| 2026-12-15 (in progress) | 2 | 1,683,282 | 0.99x | +3.6% |
| **The 3 weeks** | 12 | 1,255,709 | **0.74x** | **-0.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹570.00 | ₹644.40 | ₹436.55 | 11.6% | ₹547.93 | ₹551.73 | 1,730,472 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹643.95 | 2026-08-07 | ₹643.95 |
| cup low −29% ₹454.50 | 2026-10-26 | ₹454.50 |
| Pivot | 2026-11-23 | ₹600.55 |
| Last close | 2026-12-15 | ₹570.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 21.8% under the year's high ₹823.50 (2025-07-31) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 47.5% from ₹436.55 (2026-04-06) to ₹643.95 (2026-08-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 5.2%; the stock's usual weekly range 8.7%); ranges 6.4%, 10.8%, 7.4%, 5.8%, 8.1%, 5.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-01) traded 57.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30, 2026-11-20); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 29.4% from the left peak ₹643.95 (2026-08-07) to the low ₹454.50 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 29.4% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 29.4% against the Nifty 500's 9.8% over the same weeks: 3.0x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 3 of the cup's 15 weekly closes (20.0%) in its lower third (≤ ₹517.65) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.3 months, 2026-08-07 to 2026-12-15 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 16 sessions (3.2 weeks) from 2026-11-23 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹540.45 on 2026-12-11, 4.2% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 57.7% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹540.45 against the base's midpoint ₹549.23 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹540.45 against the 10-week average ₹542.11 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 10.0% from the pivot ₹600.55 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹600.55 is 6.7% below the left peak ₹643.95 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 29.4% down from the top, 2.6 months from the start (2026-08-07) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 17.8 weeks, 2026-08-07 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-01), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 93 then 95 (first third = 100); -11.4% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 23.9% over 12 weeks (2026-02-27 → 2026-05-22) and has improved for 30 weeks since; still 13.1% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +15.7%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +1.9% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-23 | Right side of the W forming for 16 sessions; pivot ₹593.65 is 4.1% above the last close ₹570.00 | no | clear uptrend, depth, vs market, base length, consolidation |
| Flat base | 2026-11-23 | Flat base forming for 16 sessions; pivot ₹600.55 is 5.4% above the last close ₹570.00 | no | clear uptrend, flat length, consolidation |
| Flat base | 2025-09-04 | Breakout on 2026-01-05 over the pivot ₹612.00 on volume +211.1% vs normal; last close ₹570.00, -6.9% from the pivot | no | clear uptrend, prior uptrend, flat depth, rs recovery, rs outperform |
| Cup with handle | 2025-11-21 | Breakout on 2026-01-02 over the pivot ₹593.35 on volume +80.0% vs normal; last close ₹570.00, -3.9% from the pivot | no | clear uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
