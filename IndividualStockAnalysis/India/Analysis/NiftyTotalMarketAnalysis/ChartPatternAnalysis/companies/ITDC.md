# ITDC — INDIA TOUR. DEV. CO. LTD.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 101 sessions; pivot ₹728.00 is 14.0% above the last close ₹638.45.** Does not qualify — fails vs market, second bottom, handle length, upper half, above 10wk, no wedge, handle drop, rs recovery.

![weekly chart with the general market](../charts/ITDC.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 774). It ranks 774 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +14.3%, Nifty 500 +1.6%, Nifty Microcap 250 +11.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2016-12-30 (9.9 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.21x the average day of the 10 weeks before them — lighter — week by week 0.34x → 0.19x → 0.12x (falling), while the price went -2.9%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (326,662 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 110,936 | 0.34x | +2.5% |
| 2026-12-04 | 5 | 63,027 | 0.19x | -1.6% |
| 2026-12-11 | 5 | 39,742 | 0.12x | -3.7% |
| **The 3 weeks** | 14 | 68,399 | **0.21x** | **-2.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹638.45 | ₹822.00 | ₹368.00 | 22.3% | ₹645.46 | ₹653.07 | 232,839 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹822.00 | 2026-07-20 | ₹822.00 |
| 1st bottom | 2026-09-09 | ₹627.10 |
| middle of the W | 2026-09-10 | ₹736.60 |
| 2nd bottom +2.9% | 2026-09-29 | ₹645.55 |
| Pivot | 2026-09-30 | ₹728.00 |
| Last close | 2026-12-11 | ₹638.45 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 123.4% from ₹368.00 (2026-03-30) to ₹822.00 (2026-07-20) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.6%; the stock's usual weekly range 7.7%); ranges 9.8%, 14.1%, 4.7%, 6.5%, 6.0%, 6.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-28) traded 9.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 23.7% from the peak ₹822.00 (2026-07-20) to the low ₹627.10 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 23.7% against the Nifty 500's 3.5% over the same weeks: 6.7x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 4.7 months, 2026-07-20 to 2026-12-11 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹645.55 (2026-09-29) is +2.9% against the first ₹627.10 (2026-09-09) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹736.60 (2026-09-10) is 10.4% below the peak ₹822.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹728.00 (2026-09-30) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 50 sessions (10.0 weeks) from 2026-09-30 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹579.15 on 2026-10-26, 11.7% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 6.9% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹579.15 against the base's midpoint ₹724.55 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹579.15 against the 10-week average ₹653.20 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 20.4% from the pivot ₹728.00 | ❌ **fail** |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 23.7% down from the top, 2.3 months from the start (2026-07-20) to the second bottom (2026-09-29) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 20.2 weeks, 2026-07-20 to 2026-12-11 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-08-14), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 101 then 93 (first third = 100); -18.1% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 18.1% over 20 weeks (2026-07-24 → 2026-12-11) and has improved for 0 weeks since; still 18.1% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock +10.3%, the Nifty 500 +9.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -2.2% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-13 | Right side of the W forming for 20 sessions; pivot ₹699.85 is 9.6% above the last close ₹638.45 | no | clear uptrend, vs market, base length, rs recovery |
| Flat base | 2026-11-13 | Flat base forming for 20 sessions; pivot ₹722.10 is 13.1% above the last close ₹638.45 | no | clear uptrend, flat length, rs recovery |
| Base on top of base | 2026-07-15 | Second base forming for 104 sessions; pivot ₹822.00 is 28.7% above the last close ₹638.45 | no | clear uptrend, short advance, rs in base, rs recovery |
| Cup with handle | 2026-04-13 | Breakout on 2026-07-08 over the pivot ₹706.95 on volume +4018.0% vs normal; last close ₹638.45, -9.7% from the pivot | no | clear uptrend, vs market, rounded, upper half, above 10wk, handle drop |
| High tight flag | 2026-06-05 | Breakout on 2026-07-08 over the pivot ₹706.95 on volume +4018.0% vs normal; last close ₹638.45, -9.7% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, pole gain, pole weeks |
| Cup with handle | 2026-06-05 | Breakout on 2026-07-07 over the pivot ₹642.60 on volume +2330.9% vs normal; last close ₹638.45, -0.6% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, consolidation, rs in base, rs recovery |
| Double bottom | 2026-06-05 | Breakout on 2026-07-07 over the pivot ₹642.60 on volume +2330.9% vs normal; last close ₹638.45, -0.6% from the pivot | no | clear uptrend, vs market, base length, second bottom, consolidation, rs in base, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
