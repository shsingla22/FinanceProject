# CHOLAFIN — Cholamandalam Investment and Finance Company Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 15 sessions; pivot ₹1,902.50 is 8.3% above the last close ₹1,757.00.** Does not qualify — fails vs market, rounded.

![weekly chart with the general market](../charts/CHOLAFIN.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +1.5%, Nifty 500 +2.9%, Nifty 100 +1.6%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1996-05-15 (30.6 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.94x the average day of the 10 weeks before them — about the same — week by week 0.93x → 1.07x → 0.65x (mixed), while the price went -2.5%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,986,001 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 1,842,045 | 0.93x | -3.8% |
| 2026-12-11 | 5 | 2,116,532 | 1.07x | +2.9% |
| 2026-12-15 (in progress) | 2 | 1,287,131 | 0.65x | -1.4% |
| **The 3 weeks** | 12 | 1,863,929 | **0.94x** | **-2.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,757.00 | ₹1,952.50 | ₹1,299.40 | 10.0% | ₹1,719.30 | ₹1,735.77 | 1,929,054 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,952.50 | 2026-08-06 | ₹1,952.50 |
| cup low −28% ₹1,415.00 | 2026-10-26 | ₹1,415.00 |
| Pivot | 2026-11-25 | ₹1,902.50 |
| Last close | 2026-12-15 | ₹1,757.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 50.3% from ₹1,299.40 (2026-04-02) to ₹1,952.50 (2026-08-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 3.7%; the stock's usual weekly range 6.2%); ranges 5.8%, 3.0%, 6.1%, 6.0%, 5.0%, 3.5% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 91.2% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 27.5% from the left peak ₹1,952.50 (2026-08-06) to the low ₹1,415.00 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 27.5% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 27.5% against the Nifty 500's 9.8% over the same weeks: 2.8x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 5 of the cup's 14 weekly closes (35.7%) in its lower third (≤ ₹1,594.17) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.3 months, 2026-08-06 to 2026-12-15 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 15 sessions (3.0 weeks) from 2026-11-25 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,700.10 on 2026-12-07, 5.1% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 39.4% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,700.10 against the base's midpoint ₹1,683.75 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,700.10 against the 10-week average ₹1,695.77 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 10.6% from the pivot ₹1,902.50 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,902.50 is 2.6% below the left peak ₹1,952.50 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 27.5% down from the top, 2.7 months from the start (2026-08-06) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 18.0 weeks, 2026-08-06 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-09), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 91 then 94 (first third = 100); -7.8% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 15.4% over 6 weeks (2026-09-11 → 2026-10-23) and has improved for 8 weeks since; still 10.1% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +6.3%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -3.6% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-25 | Flat base forming for 15 sessions; pivot ₹1,902.50 is 8.3% above the last close ₹1,757.00 | no | flat length, consolidation, rs in base |
| Base on top of base | 2026-07-06 | Breakout on 2026-08-03 over the pivot ₹1,875.00 on volume +29.3% vs normal; last close ₹1,757.00, -6.3% from the pivot (the same base also meets the flat base rules) | no | market new lows, breakout volume |
| Double bottom | 2026-07-07 | Breakout on 2026-07-31 over the pivot ₹1,828.10 on volume +66.7% vs normal; last close ₹1,757.00, -3.9% from the pivot | no | clear uptrend, depth, vs market, base length, second bottom, consolidation |
| Flat base | 2026-05-07 | Breakout on 2026-06-24 over the pivot ₹1,742.80 on volume +47.5% vs normal; last close ₹1,757.00, +0.8% from the pivot | no | flat depth |
| Double bottom | 2026-05-07 | Breakout on 2026-06-15 over the pivot ₹1,629.90 on volume +111.2% vs normal; last close ₹1,757.00, +7.8% from the pivot | no | vs market, base length, consolidation, rs outperform |
| Base on top of base | 2025-10-24 | Breakout on 2026-01-06 over the pivot ₹1,789.10 on volume +9.4% vs normal; last close ₹1,757.00, -1.8% from the pivot (the same base also meets the flat base rules) | no | market new lows, breakout volume |
| Double bottom | 2025-10-27 | Breakout on 2026-01-02 over the pivot ₹1,759.80 on volume +12.4% vs normal; last close ₹1,757.00, -0.2% from the pivot | no | vs market, base length, second bottom, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
