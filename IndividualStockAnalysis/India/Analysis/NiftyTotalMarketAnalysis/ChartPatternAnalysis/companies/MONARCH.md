# MONARCH — MONARCH NETWORTH CAP LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 79 sessions; pivot ₹398.90 is 25.6% above the last close ₹317.50.** Does not qualify — fails vs market, second bottom, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/MONARCH.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,066). It ranks 1,066 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +4.5%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2022-01-06 (4.9 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.96x the average day of the 10 weeks before them — about the same — week by week 0.64x → 0.99x → 1.55x (rising), while the price went -6.6%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (77,355 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 49,311 | 0.64x | -1.5% |
| 2026-12-04 | 5 | 76,303 | 0.99x | -0.6% |
| 2026-12-08 (in progress) | 2 | 120,180 | 1.55x | -4.6% |
| **The 3 weeks** | 11 | 74,465 | **0.96x** | **-6.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹317.50 | ₹406.95 | ₹235.45 | 22.0% | ₹337.81 | ₹352.77 | 74,307 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹406.95 | 2026-08-14 | ₹406.95 |
| 1st bottom | 2026-08-21 | ₹341.85 |
| middle of the W | 2026-09-03 | ₹398.90 |
| 2nd bottom +2.5% | 2026-09-16 | ₹350.45 |
| Pivot | 2026-09-03 | ₹398.90 |
| Last close | 2026-12-08 | ₹317.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 72.8% from ₹235.45 (2026-03-30) to ₹406.95 (2026-08-14) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.9%; the stock's usual weekly range 6.4%); ranges 6.0%, 5.3%, 4.3%, 3.5%, 5.6%, 7.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-21) traded 56.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 16.0% from the peak ₹406.95 (2026-08-14) to the low ₹341.85 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 16.0% against the Nifty 500's 0.9% over the same weeks: 18.1x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.8 months, 2026-08-14 to 2026-12-08 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹350.45 (2026-09-16) is +2.5% against the first ₹341.85 (2026-08-21) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹398.90 (2026-09-03) is 2.0% below the peak ₹406.95 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹398.90 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 16.0% down from the top, 1.1 months from the start (2026-08-14) to the second bottom (2026-09-16) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 15.8 weeks, 2026-08-14 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-08-21), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 87 (first third = 100); -21.0% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 21.4% over 19 weeks (2026-07-31 → 2026-12-08) and has improved for 0 weeks since; still 21.4% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -5.3%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -18.6% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-10-30 | Flat base forming for 27 sessions; pivot ₹366.00 is 15.3% above the last close ₹317.50 | no | clear uptrend, rs in base, rs recovery, rs outperform |
| Flat base | 2026-05-27 | Breakout on 2026-07-27 over the pivot ₹370.95 on volume +3298.9% vs normal; last close ₹317.50, -14.4% from the pivot — since fallen below the base's last low | no | clear uptrend |
| Ascending base | 2026-03-25 | Breakout on 2026-06-19 over the pivot ₹348.80 on volume +131.0% vs normal; last close ₹317.50, -9.0% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks, rs recovery |
| Base on top of base | 2026-04-08 | Breakout on 2026-05-07 over the pivot ₹313.75 on volume +1.6% vs normal; last close ₹317.50, +1.2% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, breakout volume, consolidation, rs recovery |
| Double bottom | 2026-01-02 | Breakout on 2026-04-07 over the pivot ₹281.30 on volume -7.7% vs normal; last close ₹317.50, +12.9% from the pivot | no | clear uptrend, prior uptrend, breakout volume, heavy selling, rs recovery, rs outperform |
| Cup with handle | 2025-11-18 | Breakout on 2026-01-01 over the pivot ₹313.80 on volume -36.9% vs normal; last close ₹317.50, +1.2% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, base length, upper half, above 10wk, breakout volume, rs recovery, rs outperform |
| Double bottom | 2025-11-18 | Breakout on 2026-01-01 over the pivot ₹313.80 on volume -36.9% vs normal; last close ₹317.50, +1.2% from the pivot (another base of the same kind, from 2025-09-16, broke out the same day) | no | clear uptrend, prior uptrend, depth, vs market, base length, second bottom, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
