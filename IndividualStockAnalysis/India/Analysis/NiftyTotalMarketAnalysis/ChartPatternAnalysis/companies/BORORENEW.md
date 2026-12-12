# BORORENEW — Borosil Renewables Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 266 sessions; pivot ₹669.90 is 62.2% above the last close ₹413.00.** Does not qualify — fails vs market, base length, wide loose, rs recovery, rs outperform.

![weekly chart with the general market](../charts/BORORENEW.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -26.9%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2018-05-25 (8.5 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 2.89x the average day of the 10 weeks before them — heavier — week by week 1.76x → 4.48x → 1.17x (mixed), while the price went +11.4%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (450,128 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 792,553 | 1.76x | -0.1% |
| 2026-12-04 | 5 | 2,017,897 | 4.48x | +8.5% |
| 2026-12-08 (in progress) | 2 | 527,124 | 1.17x | +2.9% |
| **The 3 weeks** | 11 | 1,301,268 | **2.89x** | **+11.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹413.00 | ₹669.90 | ₹358.95 | 38.4% | ₹402.64 | ₹495.31 | 613,452 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹721.00 | 2025-11-12 | ₹721.00 |
| 1st bottom | 2026-03-30 | ₹374.40 |
| middle of the W | 2026-07-10 | ₹669.90 |
| 2nd bottom -1.4% | 2026-11-02 | ₹369.00 |
| Pivot | 2026-07-10 | ₹669.90 |
| Last close | 2026-12-08 | ₹413.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 70.1% from ₹423.75 (2024-11-21) to ₹721.00 (2025-11-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 5.4%; the stock's usual weekly range 9.1%); ranges 13.8%, 5.7%, 13.3%, 5.5%, 14.0%, 4.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 33.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-12-04); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 48.8% from the peak ₹721.00 (2025-11-12) to the low ₹369.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 48.8% against the Nifty 500's 14.8% over the same weeks: 3.3x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 12.8 months, 2025-11-12 to 2026-12-08 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹369.00 (2026-11-02) is -1.4% against the first ₹374.40 (2026-03-30) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹669.90 (2026-07-10) is 7.1% below the peak ₹721.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹669.90 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 48.8% down from the top, 11.7 months from the start (2025-11-12) to the second bottom (2026-11-02) — too deep and too long | ❌ **fail** |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 53.2 weeks, 2025-11-12 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-05-15); 2 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-02-27, 2026-09-18), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 106 then 88 (first third = 100); -38.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 43.9% over 19 weeks (2026-07-10 → 2026-11-20) and has improved for 3 weeks since; still 38.0% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -19.6%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -3.7% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-11 | Flat base forming for 19 sessions; pivot ₹431.80 is 4.6% above the last close ₹413.00 | no | clear uptrend, prior uptrend, flat length, flat depth, consolidation, rs recovery, rs outperform |
| Base on top of base | 2026-06-18 | Breakout on 2026-07-09 over the pivot ₹631.90 on volume +529.0% vs normal; last close ₹413.00, -34.6% from the pivot — since fallen below the base's last low | no | clear uptrend, second length, market new lows, consolidation, rs recovery |
| Flat base | 2026-05-08 | Breakout on 2026-06-17 over the pivot ₹574.70 on volume +62.6% vs normal; last close ₹413.00, -28.1% from the pivot — since fallen below the base's last low | no | clear uptrend, flat depth, rs recovery |
| Double bottom | 2026-05-08 | Breakout on 2026-06-03 over the pivot ₹533.65 on volume +1388.5% vs normal; last close ₹413.00, -22.6% from the pivot | no | clear uptrend, vs market, base length, consolidation, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
