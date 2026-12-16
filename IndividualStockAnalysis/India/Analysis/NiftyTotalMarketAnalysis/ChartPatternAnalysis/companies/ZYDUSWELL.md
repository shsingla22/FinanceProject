# ZYDUSWELL — Zydus Wellness Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 68 sessions; pivot ₹526.85 is 24.2% above the last close ₹424.30.** Does not qualify — fails vs market, second bottom, upper half, above 10wk, handle drop, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/ZYDUSWELL.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +0.1%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2009-11-13 (17.1 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.76x the average day of the 10 weeks before them — about the same — week by week 0.68x → 0.96x → 0.47x (mixed), while the price went -5.8%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (217,019 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 147,857 | 0.68x | +1.0% |
| 2026-12-11 | 5 | 208,046 | 0.96x | -5.5% |
| 2026-12-15 (in progress) | 2 | 102,397 | 0.47x | -1.3% |
| **The 3 weeks** | 12 | 165,359 | **0.76x** | **-5.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹424.30 | ₹611.85 | ₹367.55 | 30.6% | ₹459.36 | ₹507.71 | 212,621 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹581.00 | 2026-09-07 | ₹581.00 |
| 1st bottom | 2026-10-05 | ₹482.00 |
| middle of the W | 2026-10-14 | ₹520.00 |
| 2nd bottom -5.7% | 2026-10-23 | ₹454.45 |
| Pivot | 2026-11-03 | ₹526.85 |
| Last close | 2026-12-15 | ₹424.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 5.0% under the year's high ₹611.85 (2026-07-20); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 58.1% from ₹367.55 (2026-03-02) to ₹581.00 (2026-09-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 6 (range ≤ 4.7%; the stock's usual weekly range 7.8%); ranges 4.1%, 6.8%, 7.8%, 4.6%, 7.3%, 4.2% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 20.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 21.8% from the peak ₹581.00 (2026-09-07) to the low ₹454.45 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 21.8% against the Nifty 500's 7.5% over the same weeks: 2.9x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.3 months, 2026-09-07 to 2026-12-15 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹454.45 (2026-10-23) is -5.7% against the first ₹482.00 (2026-10-05) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹520.00 (2026-10-14) is 10.5% below the peak ₹581.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹526.85 (2026-11-03) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 30 sessions (6.0 weeks) from 2026-11-03 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹421.60 on 2026-12-15, 9.7% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 23.3% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹421.60 against the base's midpoint ₹517.73 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹421.60 against the 10-week average ₹459.36 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 20.0% from the pivot ₹526.85 | ❌ **fail** |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 21.8% down from the top, 1.5 months from the start (2026-09-07) to the second bottom (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 13.6 weeks, 2026-09-07 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-09), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 92 then 80 (first third = 100); -27.4% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 31.7% over 24 weeks (2026-07-03 → 2026-12-15) and has improved for 0 weeks since; still 31.7% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -15.0%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -13.6% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-03 | Flat base forming for 30 sessions; pivot ₹526.85 is 24.2% above the last close ₹424.30 | no | clear uptrend, flat depth, sideways, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-04-06 | Breakout on 2026-06-29 over the pivot ₹552.40 on volume +2576.1% vs normal; last close ₹424.30, -23.2% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | market new lows |
| Double bottom | 2026-05-12 | Breakout on 2026-06-22 over the pivot ₹535.45 on volume +15.4% vs normal; last close ₹424.30, -20.8% from the pivot (another base of the same kind, from 2026-04-13, broke out the same day) | no | depth, vs market, base length, second bottom, breakout volume |
| Double bottom | 2025-10-23 | Breakout on 2026-04-06 over the pivot ₹486.80 on volume +1482.8% vs normal; last close ₹424.30, -12.8% from the pivot | no | vs market, second bottom, rs outperform |
| Double bottom | 2026-01-07 | Breakout on 2026-03-25 over the pivot ₹450.65 on volume -72.1% vs normal; last close ₹424.30, -5.8% from the pivot | no | vs market, base length, second bottom, shakeout, upper half, above 10wk, breakout volume, rs outperform |
| Ascending base | 2026-02-11 | Breakout on 2026-03-25 over the pivot ₹450.65 on volume -72.1% vs normal; last close ₹424.30, -5.8% from the pivot | no | clear uptrend, three pullbacks, higher lows, market pullbacks, breakout volume, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
