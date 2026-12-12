# POWERICA — POWERICA LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-09-29 over the pivot ₹598.70 on volume +308.6% vs normal; last close ₹476.95, -20.3% from the pivot.** Does not qualify — fails vs market, second bottom, rs recovery.

**§11:** -20.3% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/POWERICA.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 690). Its size segment is the Nifty Microcap 250. Over the last year: the stock +22.3%, Nifty 500 +16.0%, Nifty Microcap 250 +26.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2026-04-02 (0.7 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.52x the average day of the 10 weeks before them — lighter — week by week 0.36x → 0.32x → 1.35x (mixed), while the price went -1.1%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (184,262 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 66,566 | 0.36x | -0.7% |
| 2026-12-04 | 5 | 58,881 | 0.32x | +2.6% |
| 2026-12-08 (in progress) | 2 | 247,910 | 1.35x | -3.0% |
| **The 3 weeks** | 11 | 96,045 | **0.52x** | **-1.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹476.95 | ₹676.95 | ₹365.10 | 29.5% | ₹500.40 | ₹536.13 | 172,863 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹676.95 | 2026-06-24 | ₹676.95 |
| 1st bottom | 2026-07-08 | ₹538.00 |
| middle of the W | 2026-07-16 | ₹598.70 |
| 2nd bottom -5.2% | 2026-08-07 | ₹510.00 |
| Pivot | 2026-07-16 | ₹598.70 |
| Breakout | 2026-09-29 | ₹599.75 |
| Last close | 2026-12-08 | ₹476.95 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | only 55 sessions of history before the left peak | — n/a |
| General · core | Look for at least a 30% increase in the prior uptrend. | only 55 sessions of history before the left peak | — n/a |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 7.0%; the stock's usual weekly range 11.6%); ranges 4.8%, 8.3%, 13.4%, 11.1%, 6.9%, 11.2% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-18) traded 39.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-01); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 24.7% from the peak ₹676.95 (2026-06-24) to the low ₹510.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 24.7% against the Nifty 500's 2.2% over the same weeks: 11.0x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.2 months, 2026-06-24 to 2026-09-29 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹510.00 (2026-08-07) is -5.2% against the first ₹538.00 (2026-07-08) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹598.70 (2026-07-16) is 11.6% below the peak ₹676.95 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹598.70 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +308.6% against the 50-day average on 2026-09-29 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹599.75, +0.2% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 24.7% down from the top, 1.4 months from the start (2026-06-24) to the second bottom (2026-08-07) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 13.4 weeks, 2026-06-24 to 2026-09-28 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-07-10), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 89 then 98 (first third = 100); -11.4% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 23.0% over 9 weeks (2026-06-25 → 2026-08-28) and has improved for 5 weeks since; still 11.4% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | under six months of history | — n/a |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +15.0% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-08-13 | Breakout on 2026-09-29 over the pivot ₹594.25 on volume +308.6% vs normal; last close ₹476.95, -19.7% from the pivot — since fallen below the base's last low | no | clear uptrend, flat depth, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
