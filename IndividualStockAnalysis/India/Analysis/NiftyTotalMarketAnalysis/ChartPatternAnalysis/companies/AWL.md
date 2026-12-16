# AWL — AWL Agri Business Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-10-15 over the pivot ₹189.33 on volume +58.6% vs normal; last close ₹157.94, -16.6% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, base length, second bottom, rs recovery.

**§11:** -16.6% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/AWL.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -35.8%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2022-02-08 (4.8 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.58x the average day of the 10 weeks before them — lighter — week by week 0.58x → 0.47x → 0.83x (mixed), while the price went -6.7%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (2,435,685 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 1,411,840 | 0.58x | -2.2% |
| 2026-12-11 | 5 | 1,150,988 | 0.47x | -2.0% |
| 2026-12-15 (in progress) | 2 | 2,011,949 | 0.83x | -2.6% |
| **The 3 weeks** | 12 | 1,403,170 | **0.58x** | **-6.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹157.94 | ₹251.00 | ₹157.15 | 37.1% | ₹168.38 | ₹181.49 | 2,139,907 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹204.82 | 2026-08-25 | ₹204.82 |
| 1st bottom | 2026-09-11 | ₹181.00 |
| middle of the W | 2026-09-24 | ₹189.33 |
| 2nd bottom -4.6% | 2026-09-29 | ₹172.60 |
| Pivot | 2026-09-24 | ₹189.33 |
| Breakout | 2026-10-15 | ₹190.54 |
| Last close | 2026-12-15 | ₹157.94 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 27.6% under the year's high ₹282.90 (2025-11-21) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 19.6% from ₹171.19 (2026-03-16) to ₹204.82 (2026-08-25) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 3.5%; the stock's usual weekly range 5.9%); ranges 6.5%, 8.1%, 9.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-18) traded 51.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 15.7% from the peak ₹204.82 (2026-08-25) to the low ₹172.60 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 15.7% against the Nifty 500's 6.4% over the same weeks: 2.5x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.7 months, 2026-08-25 to 2026-10-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹172.60 (2026-09-29) is -4.6% against the first ₹181.00 (2026-09-11) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹189.33 (2026-09-24) is 7.6% below the peak ₹204.82 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹189.33 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +58.6% against the 50-day average on 2026-10-15 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹190.54, +0.6% over the pivot, in the lower half of the day's range | ❌ **fail** |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 15.7% down from the top, 1.1 months from the start (2026-08-25) to the second bottom (2026-09-29) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 7.0 weeks, 2026-08-25 to 2026-10-14 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-09-18), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 103 (first third = 100); +2.4% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 32.1% over 34 weeks (2025-10-31 → 2026-06-25) and has improved for 16 weeks since; still 26.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-10-14: the stock +4.7%, the Nifty 500 -0.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +6.0% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-05-07 | Breakout on 2026-08-26 over the pivot ₹198.95 on volume -2.8% vs normal; last close ₹157.94, -20.6% from the pivot | no | clear uptrend, prior uptrend, vs market, breakout volume, rs recovery, rs outperform |
| Flat base | 2026-03-11 | Breakout on 2026-04-22 over the pivot ₹198.81 on volume +202.7% vs normal; last close ₹157.94, -20.6% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
