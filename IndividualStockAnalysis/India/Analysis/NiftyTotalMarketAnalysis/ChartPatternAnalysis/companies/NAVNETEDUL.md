# NAVNETEDUL — NAVNEET EDUCATION LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 205 sessions; pivot ₹162.60 is 38.4% above the last close ₹117.47.** Does not qualify — fails base length, heavy selling, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/NAVNETEDUL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,061). It ranks 1,061 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -17.9%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-02-08 (31.8 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.99x the average day of the 10 weeks before them — about the same — week by week 1.18x → 1.03x → 0.52x (falling), while the price went -2.4%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (155,809 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 184,306 | 1.18x | -1.6% |
| 2026-12-04 | 5 | 160,757 | 1.03x | -0.9% |
| 2026-12-08 (in progress) | 2 | 81,650 | 0.52x | +0.0% |
| **The 3 weeks** | 11 | 154,937 | **0.99x** | **-2.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹117.47 | ₹165.90 | ₹115.96 | 29.2% | ₹121.79 | ₹132.01 | 163,199 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹165.90 | 2026-02-09 | ₹165.90 |
| 1st bottom | 2026-03-30 | ₹121.50 |
| middle of the W | 2026-04-17 | ₹162.60 |
| 2nd bottom -0.9% | 2026-09-29 | ₹120.35 |
| Pivot | 2026-04-17 | ₹162.60 |
| Last close | 2026-12-08 | ₹117.47 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 1.5% under the year's high ₹168.50 (2025-09-04); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 30.1% from ₹127.51 (2025-02-14) to ₹165.90 (2026-02-09) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 7.3%, 7.0%, 5.9%, 3.7%, 3.2%, 2.2% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 17.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30, 2026-11-08); 1 such down week(s) (2026-10-23) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 27.5% from the peak ₹165.90 (2026-02-09) to the low ₹120.35 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 27.5% against the Nifty 500's 13.7% over the same weeks: 2.0x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 9.9 months, 2026-02-09 to 2026-12-08 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹120.35 (2026-09-29) is -0.9% against the first ₹121.50 (2026-03-30) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹162.60 (2026-04-17) is 2.0% below the peak ₹165.90 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹162.60 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 27.5% down from the top, 7.6 months from the start (2026-02-09) to the second bottom (2026-09-29) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 41.0 weeks, 2026-02-09 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 2 down week(s) on 2x+ the 10-week average volume (2026-07-17, 2026-08-07); 1 up week(s) on such volume | ❌ **fail** |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-03-13, 2026-08-07), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 85 (first third = 100); -27.7% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 30.3% over 34 weeks (2026-04-17 → 2026-12-08) and has improved for 0 weeks since; still 30.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -15.9%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -16.2% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-31 | Right side of the W forming for 68 sessions; pivot ₹135.03 is 14.9% above the last close ₹117.47 | no | clear uptrend, prior uptrend, rs recovery, rs outperform |
| Double bottom | 2026-11-05 | Right side of the W forming for 23 sessions; pivot ₹126.24 is 7.5% above the last close ₹117.47 | no | clear uptrend, prior uptrend, vs market, base length, second bottom, rs in base, rs recovery, rs outperform |
| Flat base | 2026-08-31 | Flat base forming for 68 sessions; pivot ₹138.51 is 17.9% above the last close ₹117.47 | no | clear uptrend, prior uptrend, flat depth, rs recovery, rs outperform |
| Cup with handle | 2026-01-08 | Breakout on 2026-02-03 over the pivot ₹147.99 on volume +1861.1% vs normal; last close ₹117.47, -20.6% from the pivot — since fallen below the base's last low | no | prior uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, consolidation, rs in base, rs recovery, rs outperform |
| Double bottom | 2025-10-30 | Breakout on 2026-02-03 over the pivot ₹158.00 on volume +1861.1% vs normal; last close ₹117.47, -25.7% from the pivot | no | vs market, rs recovery, rs outperform |
| Flat base | 2026-01-08 | Breakout on 2026-02-03 over the pivot ₹158.00 on volume +1861.1% vs normal; last close ₹117.47, -25.7% from the pivot — since fallen below the base's last low | no | prior uptrend, flat length, consolidation, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
