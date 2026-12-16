# ARKADE — ARKADE DEVELOPERS LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-07-07 over the pivot ₹127.00 on volume +793.4% vs normal; last close ₹122.77, -3.3% from the pivot.** Does not qualify — fails clear uptrend, vs market, base length, rs recovery, rs outperform.

**§11:** -3.3% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/ARKADE.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,121). It ranks 1,121 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -21.1%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2024-09-24 (2.2 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"). It made its 52-week low ₹92.62 on 2026-03-30, with the Nifty 500 in a correction, and is +32.6% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 2.51x the average day of the 10 weeks before them — heavier — week by week 1.40x → 3.81x → 2.03x (mixed), while the price went +4.5%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (199,488 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 279,099 | 1.40x | -3.5% |
| 2026-12-11 | 5 | 759,994 | 3.81x | +10.8% |
| 2026-12-15 (in progress) | 2 | 405,952 | 2.03x | -2.3% |
| **The 3 weeks** | 12 | 500,614 | **2.51x** | **+4.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹122.77 | ₹160.37 | ₹92.62 | 23.4% | ₹114.34 | ₹121.85 | 278,084 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹131.00 | 2026-05-04 | ₹131.00 |
| 1st bottom | 2026-05-15 | ₹114.00 |
| middle of the W | 2026-05-27 | ₹127.00 |
| 2nd bottom -3.4% | 2026-06-01 | ₹110.10 |
| Pivot | 2026-05-27 | ₹127.00 |
| Breakout | 2026-07-07 | ₹131.06 |
| Last close | 2026-12-15 | ₹122.77 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 38.7% under the year's high ₹213.69 (2025-07-18) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 41.4% from ₹92.62 (2026-03-30) to ₹131.00 (2026-05-04) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 4.4%; the stock's usual weekly range 7.3%); ranges 5.8%, 3.7%, 4.5%, 8.4%, 4.0%, 8.1% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-05-22) traded 30.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-10); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 16.0% from the peak ₹131.00 (2026-05-04) to the low ₹110.10 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 16.0% against the Nifty 500's 3.9% over the same weeks: 4.1x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.1 months, 2026-05-04 to 2026-07-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹110.10 (2026-06-01) is -3.4% against the first ₹114.00 (2026-05-15) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹127.00 (2026-05-27) is 3.1% below the peak ₹131.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹127.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +793.4% against the 50-day average on 2026-07-07 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹131.06, +3.2% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 16.0% down from the top, 0.9 months from the start (2026-05-04) to the second bottom (2026-06-01) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 8.8 weeks, 2026-05-04 to 2026-07-06 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-05-15), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 104 (first third = 100); -0.3% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 46.4% over 36 weeks (2025-07-18 → 2026-03-27) and has improved for 15 weeks since; still 39.9% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-07-06: the stock -7.7%, the Nifty 500 -1.0% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +6.0% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-05-04 | Breakout on 2026-07-07 over the pivot ₹131.00 on volume +793.4% vs normal; last close ₹122.77, -6.3% from the pivot | no | clear uptrend, flat depth, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
