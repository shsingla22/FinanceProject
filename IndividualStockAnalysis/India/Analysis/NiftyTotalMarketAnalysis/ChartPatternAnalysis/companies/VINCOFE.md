# VINCOFE — VINTAGE COFFEE N BVRGS L

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 56 sessions; pivot ₹172.51 is 14.0% above the last close ₹151.39.** Does not qualify — fails vs market, base length, second bottom, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/VINCOFE.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,064). It ranks 1,064 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -7.1%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2024-10-18 (2.2 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.64x the average day of the 10 weeks before them — lighter — week by week 0.35x → 0.86x → 0.83x (mixed), while the price went -0.0%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,360,751 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 476,051 | 0.35x | -1.5% |
| 2026-12-11 | 5 | 1,165,416 | 0.86x | +5.3% |
| 2026-12-15 (in progress) | 2 | 1,122,633 | 0.83x | -3.6% |
| **The 3 weeks** | 12 | 871,050 | **0.64x** | **-0.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹151.39 | ₹191.35 | ₹120.24 | 20.9% | ₹155.62 | ₹159.50 | 1,179,046 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹191.35 | 2026-09-24 | ₹191.35 |
| 1st bottom | 2026-11-02 | ₹142.97 |
| middle of the W | 2026-11-05 | ₹172.51 |
| 2nd bottom +2.8% | 2026-11-23 | ₹146.94 |
| Pivot | 2026-11-05 | ₹172.51 |
| Last close | 2026-12-15 | ₹151.39 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 59.1% from ₹120.24 (2026-03-16) to ₹191.35 (2026-09-24) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 4 (range ≤ 5.0%; the stock's usual weekly range 8.3%); ranges 4.3%, 3.8%, 6.1%, 5.3% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 51.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 25.3% from the peak ₹191.35 (2026-09-24) to the low ₹142.97 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 25.3% against the Nifty 500's 5.2% over the same weeks: 4.9x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.7 months, 2026-09-24 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹146.94 (2026-11-23) is +2.8% against the first ₹142.97 (2026-11-02) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹172.51 (2026-11-05) is 9.8% below the peak ₹191.35 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹172.51 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 25.3% down from the top, 2.0 months from the start (2026-09-24) to the second bottom (2026-11-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 11.2 weeks, 2026-09-24 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 85 then 80 (first third = 100); -23.2% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 24.3% over 9 weeks (2026-10-01 → 2026-12-04) and has improved for 2 weeks since; still 23.6% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -2.7%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -9.7% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-05 | Flat base forming for 28 sessions; pivot ₹172.51 is 14.0% above the last close ₹151.39 | no | rs recovery, rs outperform |
| Saucer with handle | 2026-01-08 | Breakout on 2026-08-27 over the pivot ₹169.50 on volume +308.6% vs normal; last close ₹151.39, -10.7% from the pivot | no | saucer shallow, vs market, handle length, upper half, above 10wk, handle drop |
| Double bottom | 2026-06-11 | Breakout on 2026-08-27 over the pivot ₹168.00 on volume +308.6% vs normal; last close ₹151.39, -9.9% from the pivot | no | clear uptrend, vs market, base length, second bottom |
| Base on top of base | 2026-05-27 | Breakout on 2026-08-27 over the pivot ₹169.50 on volume +308.6% vs normal; last close ₹151.39, -10.7% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Cup with handle | 2026-02-26 | Breakout on 2026-05-26 over the pivot ₹145.90 on volume +191.5% vs normal; last close ₹151.39, +3.8% from the pivot | no | clear uptrend, rounded, upper half, above 10wk, handle drop, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-02-26 | Breakout on 2026-05-26 over the pivot ₹145.90 on volume +191.5% vs normal; last close ₹151.39, +3.8% from the pivot (another base of the same kind, from 2026-04-16, broke out the same day) | no | clear uptrend, second bottom, rs in base, rs recovery, rs outperform |
| Flat base | 2026-04-16 | Breakout on 2026-05-26 over the pivot ₹145.90 on volume +191.5% vs normal; last close ₹151.39, +3.8% from the pivot | no | clear uptrend, flat depth, rs recovery, rs outperform |
| Double bottom | 2025-11-17 | Breakout on 2026-01-07 over the pivot ₹171.39 on volume +43.4% vs normal; last close ₹151.39, -11.7% from the pivot | no | vs market, base length |
| Base on top of base | 2025-12-05 | Breakout on 2026-01-07 over the pivot ₹171.39 on volume +43.4% vs normal; last close ₹151.39, -11.7% from the pivot (the same base also meets the ascending base rules) | no | market new lows |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
