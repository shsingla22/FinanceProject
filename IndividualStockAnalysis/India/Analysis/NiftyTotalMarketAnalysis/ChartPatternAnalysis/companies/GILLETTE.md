# GILLETTE — Gillette India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 214 sessions; pivot ₹8,433.50 is 12.4% above the last close ₹7,505.00.** Does not qualify — fails clear uptrend, prior uptrend, base length, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/GILLETTE.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -10.1%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2003-07-30 (23.4 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.82x the average day of the 10 weeks before them — about the same — week by week 1.00x → 0.53x → 1.11x (mixed), while the price went +3.6%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (23,000 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 23,066 | 1.00x | +4.1% |
| 2026-12-11 | 5 | 12,190 | 0.53x | -2.1% |
| 2026-12-15 (in progress) | 2 | 25,464 | 1.11x | +1.7% |
| **The 3 weeks** | 12 | 18,934 | **0.82x** | **+3.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹7,505.00 | ₹8,925.00 | ₹6,860.00 | 15.9% | ₹7,298.15 | ₹7,453.82 | 20,056 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹8,925.00 | 2026-02-03 | ₹8,925.00 |
| 1st bottom | 2026-03-30 | ₹7,206.00 |
| middle of the W | 2026-05-27 | ₹8,433.50 |
| 2nd bottom +0.6% | 2026-08-31 | ₹7,248.00 |
| Pivot | 2026-05-27 | ₹8,433.50 |
| Last close | 2026-12-15 | ₹7,505.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 22.4% under the year's high ₹11,500.00 (2025-07-15) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 20.4% from ₹7,411.65 (2025-02-17) to ₹8,925.00 (2026-02-03) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 3.7%; the stock's usual weekly range 6.2%); ranges 4.5%, 3.7%, 3.3%, 5.3%, 4.3%, 2.6% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-02) traded 92.2% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-04-24, 2026-05-29); 2 such down week(s) (2026-07-31, 2026-09-25) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 19.3% from the peak ₹8,925.00 (2026-02-03) to the low ₹7,206.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 19.3% against the Nifty 500's 13.7% over the same weeks: 1.4x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 10.3 months, 2026-02-03 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹7,248.00 (2026-08-31) is +0.6% against the first ₹7,206.00 (2026-03-30) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹8,433.50 (2026-05-27) is 5.5% below the peak ₹8,925.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹8,433.50 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 19.3% down from the top, 6.9 months from the start (2026-02-03) to the second bottom (2026-08-31) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 42.8 weeks, 2026-02-03 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-03-27, 2026-05-22), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 92 then 88 (first third = 100); -16.6% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 23.6% over 42 weeks (2026-02-01 → 2026-11-20) and has improved for 4 weeks since; still 19.6% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -2.8%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -2.2% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-07-27 | Breakout on 2026-12-07 over the pivot ₹7,600.00 on volume +29.4% vs normal; last close ₹7,505.00, -1.2% from the pivot | no | clear uptrend, prior uptrend, upper half, above 10wk, breakout volume, rs recovery, rs outperform |
| Double bottom | 2026-07-27 | Breakout on 2026-12-07 over the pivot ₹7,600.00 on volume +29.4% vs normal; last close ₹7,505.00, -1.2% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, upper half, above 10wk, breakout volume, rs recovery, rs outperform |
| Flat base | 2026-11-05 | Breakout on 2026-12-07 over the pivot ₹7,600.00 on volume +29.4% vs normal; last close ₹7,505.00, -1.2% from the pivot | no | clear uptrend, prior uptrend, flat length, breakout volume, rs recovery, rs outperform |
| Double bottom | 2025-11-27 | Breakout on 2026-01-30 over the pivot ₹8,529.50 on volume +493.4% vs normal; last close ₹7,505.00, -12.0% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, base length, upper half, above 10wk, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
