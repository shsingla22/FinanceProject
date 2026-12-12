# CGPOWER — CG Power and Industrial Solutions Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 17 sessions; pivot ₹841.90 is 3.9% above the last close ₹809.95.** Does not qualify — fails vs market, rounded, upper half, above 10wk, no wedge, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/CGPOWER.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +22.8%, Nifty 500 +2.0%, Nifty 100 +0.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-03-01 (31.8 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.98x the average day of the 10 weeks before them — about the same — week by week 1.00x → 1.02x → 0.82x (mixed), while the price went +2.3%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (3,351,649 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 3,357,781 | 1.00x | +0.1% |
| 2026-12-04 | 5 | 3,418,295 | 1.02x | +2.9% |
| 2026-12-08 (in progress) | 2 | 2,750,964 | 0.82x | -0.7% |
| **The 3 weeks** | 11 | 3,274,957 | **0.98x** | **+2.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹809.95 | ₹980.90 | ₹525.50 | 17.4% | ₹814.03 | ₹870.30 | 3,460,231 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹931.00 | 2026-09-10 | ₹931.00 |
| cup low −21% ₹733.75 | 2026-11-06 | ₹733.75 |
| Pivot | 2026-11-13 | ₹841.90 |
| Last close | 2026-12-08 | ₹809.95 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 5.1% under the year's high ₹980.90 (2026-07-02); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 77.2% from ₹525.50 (2026-01-27) to ₹931.00 (2026-09-10) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 5 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 7.2%, 5.5%, 3.4%, 4.5%, 2.1% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 81.2% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-11-08) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 21.2% from the left peak ₹931.00 (2026-09-10) to the low ₹733.75 (2026-11-06) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 21.2% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 21.2% against the Nifty 500's 6.6% over the same weeks: 3.2x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 1 of the cup's 10 weekly closes (10.0%) in its lower third (≤ ₹799.50) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.9 months, 2026-09-10 to 2026-12-08 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-13 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹771.00 on 2026-11-25, 3.5% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 72.2% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹771.00 against the base's midpoint ₹832.38 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹771.00 against the 10-week average ₹826.55 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 8.4% from the pivot ₹841.90 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹841.90 is 9.6% below the left peak ₹931.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 21.2% down from the top, 1.9 months from the start (2026-09-10) to the low (2026-11-06) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 12.0 weeks, 2026-09-10 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-11-08); 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 92 then 84 (first third = 100); -16.1% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 21.2% over 24 weeks (2026-06-05 → 2026-11-20) and has improved for 3 weeks since; still 20.1% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -10.3%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -9.2% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-07-02 | Right side of the W forming for 110 sessions; pivot ₹926.10 is 14.3% above the last close ₹809.95 | no | vs market, second bottom, handle length, upper half, above 10wk, handle drop, rs recovery, rs outperform |
| Double bottom | 2026-09-10 | Right side of the W forming for 60 sessions; pivot ₹841.90 is 3.9% above the last close ₹809.95 | no | vs market, second bottom, upper half, above 10wk, no wedge, rs in base, rs recovery, rs outperform |
| Flat base | 2026-11-13 | Flat base forming for 17 sessions; pivot ₹841.90 is 3.9% above the last close ₹809.95 | no | clear uptrend, flat length, consolidation, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-07-02 | Breakout on 2026-08-31 over the pivot ₹900.00 on volume -21.4% vs normal; last close ₹809.95, -10.0% from the pivot — since fallen below the base's last low | no | vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume |
| Base on top of base | 2026-05-08 | Breakout on 2026-05-27 over the pivot ₹890.00 on volume +158.2% vs normal; last close ₹809.95, -9.0% from the pivot | no | clear uptrend, second length, market new lows, consolidation |
| Flat base | 2026-03-13 | Breakout on 2026-04-16 over the pivot ₹750.00 on volume +2.4% vs normal; last close ₹809.95, +8.0% from the pivot | no | clear uptrend, flat length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
