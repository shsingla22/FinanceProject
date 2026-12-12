# NTPCGREEN — NTPC Green Energy Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 95 sessions; pivot ₹94.60 is 15.7% above the last close ₹81.73.** Does not qualify — fails clear uptrend, prior uptrend, vs market, second bottom, handle length, upper half, above 10wk, handle drop, rs recovery, rs outperform.

![weekly chart with the general market](../charts/NTPCGREEN.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -12.0%, Nifty 500 +2.0%, Nifty Midcap 150 +2.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2024-11-27 (2.0 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.46x the average day of the 10 weeks before them — lighter — week by week 0.60x → 0.40x → 0.33x (falling), while the price went -1.8%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (3,191,968 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 1,912,463 | 0.60x | -1.2% |
| 2026-12-04 | 5 | 1,283,896 | 0.40x | -1.5% |
| 2026-12-08 (in progress) | 2 | 1,040,250 | 0.33x | +0.9% |
| **The 3 weeks** | 11 | 1,468,166 | **0.46x** | **-1.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹81.73 | ₹119.95 | ₹79.00 | 31.9% | ₹84.12 | ₹90.77 | 2,587,662 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹99.60 | 2026-07-23 | ₹99.60 |
| 1st bottom | 2026-09-16 | ₹85.16 |
| middle of the W | 2026-09-24 | ₹95.98 |
| 2nd bottom +2.9% | 2026-10-08 | ₹87.62 |
| Pivot | 2026-10-12 | ₹94.60 |
| Last close | 2026-12-08 | ₹81.73 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 17.0% under the year's high ₹119.95 (2026-04-27) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 18.6% from ₹84.00 (2026-03-02) to ₹99.60 (2026-07-23) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 6 (range ≤ 3.0%; the stock's usual weekly range 4.9%); ranges 4.6%, 3.2%, 2.4%, 3.1%, 2.5%, 1.8% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-11) traded 36.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 14.5% from the peak ₹99.60 (2026-07-23) to the low ₹85.16 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.5% against the Nifty 500's 5.6% over the same weeks: 2.6x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 4.5 months, 2026-07-23 to 2026-12-08 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹87.62 (2026-10-08) is +2.9% against the first ₹85.16 (2026-09-16) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹95.98 (2026-09-24) is 3.6% below the peak ₹99.60 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹94.60 (2026-10-12) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 40 sessions (8.0 weeks) from 2026-10-12 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹79.00 on 2026-10-23, 13.7% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 35.3% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹79.00 against the base's midpoint ₹92.38 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹79.00 against the 10-week average ₹89.53 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 16.5% from the pivot ₹94.60 | ❌ **fail** |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.5% down from the top, 2.5 months from the start (2026-07-23) to the second bottom (2026-10-08) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 19.0 weeks, 2026-07-23 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-09-04, 2026-10-09), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 102 then 89 (first third = 100); -19.9% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 31.3% over 33 weeks (2026-04-17 → 2026-12-04) and has improved for 1 weeks since; still 31.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -18.1%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -10.6% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-05 | Flat base forming for 23 sessions; pivot ₹85.68 is 4.8% above the last close ₹81.73 | no | clear uptrend, prior uptrend, flat length, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-03-12 | Breakout on 2026-04-15 over the pivot ₹106.09 on volume +22.7% vs normal; last close ₹81.73, -23.0% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, breakout volume |
| Double bottom | 2025-10-30 | Breakout on 2026-03-12 over the pivot ₹97.39 on volume +4333.9% vs normal; last close ₹81.73, -16.1% from the pivot (another base of the same kind, from 2026-01-05, broke out the same day) | no | clear uptrend, prior uptrend, vs market, second bottom, rs in base, rs recovery, rs outperform |
| Flat base | 2026-01-05 | Breakout on 2026-03-12 over the pivot ₹97.39 on volume +4333.9% vs normal; last close ₹81.73, -16.1% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
