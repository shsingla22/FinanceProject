# TVSSCS — TVS Supply Chain Solutions Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-09-18 over the pivot ₹133.66 on volume +50.1% vs normal; last close ₹118.62, -11.3% from the pivot.** Does not qualify — fails vs market, base length, second bottom, consolidation.

**§11:** -11.2% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/TVSSCS.png)

**The market around it.** It ranks 782 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +14.8%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2023-08-23 (3.3 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.33x the average day of the 10 weeks before them — lighter — week by week 0.47x → 0.25x → 0.22x (falling), while the price went -6.2%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,864,856 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 873,387 | 0.47x | -2.3% |
| 2026-12-11 | 5 | 459,768 | 0.25x | +0.2% |
| 2026-12-15 (in progress) | 2 | 401,778 | 0.22x | -4.1% |
| **The 3 weeks** | 12 | 622,444 | **0.33x** | **-6.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹118.62 | ₹149.90 | ₹90.32 | 20.9% | ₹120.43 | ₹127.51 | 1,793,544 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹141.00 | 2026-08-24 | ₹141.00 |
| 1st bottom | 2026-08-27 | ₹129.50 |
| middle of the W | 2026-08-28 | ₹133.66 |
| 2nd bottom -5.0% | 2026-09-10 | ₹123.00 |
| Pivot | 2026-08-28 | ₹133.66 |
| Breakout | 2026-09-18 | ₹133.85 |
| Last close | 2026-12-15 | ₹118.62 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 3.8% under the year's high ₹146.50 (2026-07-10); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 56.1% from ₹90.32 (2026-03-30) to ₹141.00 (2026-08-24) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 5.0%; the stock's usual weekly range 8.4%); ranges 9.4%, 10.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-04) traded 22.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 12.8% from the peak ₹141.00 (2026-08-24) to the low ₹123.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 12.8% against the Nifty 500's 2.8% over the same weeks: 4.6x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 0.8 months, 2026-08-24 to 2026-09-18 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹123.00 (2026-09-10) is -5.0% against the first ₹129.50 (2026-08-27) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹133.66 (2026-08-28) is 5.2% below the peak ₹141.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹133.66 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +50.1% against the 50-day average on 2026-09-18 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹133.85, +0.1% over the pivot, in the lower half of the day's range | ❌ **fail** |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 12.8% down from the top, 0.6 months from the start (2026-08-24) to the second bottom (2026-09-10) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.6 weeks, 2026-08-24 to 2026-09-17 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-08-28), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 102 then 103 (first third = 100); +2.7% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 5.4% under its 52-week high (2026-07-10) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-09-17: the stock +25.0%, the Nifty 500 +5.9% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +1.8% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-02-13 | Breakout on 2026-06-05 over the pivot ₹127.50 on volume +763.8% vs normal; last close ₹118.62, -7.0% from the pivot (another base of the same kind, from 2026-05-08, broke out the same day) | no | clear uptrend, vs market, rounded, upper half, above 10wk, no wedge, rs recovery |
| Double bottom | 2026-05-08 | Breakout on 2026-06-05 over the pivot ₹126.85 on volume +763.8% vs normal; last close ₹118.62, -6.5% from the pivot | no | clear uptrend, vs market, base length, second bottom, consolidation, rs recovery |
| Flat base | 2026-05-08 | Breakout on 2026-06-05 over the pivot ₹127.50 on volume +763.8% vs normal; last close ₹118.62, -7.0% from the pivot | no | clear uptrend, flat length, consolidation, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
