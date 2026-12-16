# SUNTECK — Sunteck Realty Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-12-14 over the pivot ₹341.60 on volume +7.1% vs normal; last close ₹346.25, +1.4% from the pivot.** Does not qualify — fails clear uptrend, vs market, base length, upper half, breakout volume, heavy selling, rs recovery.

**§11:** +1.4% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/SUNTECK.png)

**The market around it.** It ranks 908 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -14.4%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2009-11-13 (17.1 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.53x the average day of the 10 weeks before them — lighter — week by week 0.48x → 0.49x → 0.77x (rising), while the price went +4.2%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (667,792 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 322,254 | 0.48x | +0.1% |
| 2026-12-11 | 5 | 324,801 | 0.49x | -0.6% |
| 2026-12-15 (in progress) | 2 | 511,440 | 0.77x | +4.7% |
| **The 3 weeks** | 12 | 354,846 | **0.53x** | **+4.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹346.25 | ₹443.30 | ₹258.50 | 21.9% | ₹309.52 | ₹303.07 | 689,308 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹382.40 | 2026-04-22 | ₹382.40 |
| 1st bottom | 2026-06-11 | ₹272.50 |
| middle of the W | 2026-07-06 | ₹343.00 |
| 2nd bottom -0.2% | 2026-09-16 | ₹272.00 |
| Pivot | 2026-12-02 | ₹341.60 |
| Breakout | 2026-12-14 | ₹343.60 |
| Last close | 2026-12-15 | ₹346.25 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 20.1% under the year's high ₹478.75 (2025-06-09) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 41.2% from ₹270.75 (2026-03-30) to ₹382.40 (2026-04-22) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.4%; the stock's usual weekly range 7.4%); ranges 8.8%, 6.5%, 5.5%, 7.3%, 5.0%, 7.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-09) traded 13.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30); 1 such down week(s) (2026-10-23) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 28.9% from the peak ₹382.40 (2026-04-22) to the low ₹272.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 28.9% against the Nifty 500's 5.6% over the same weeks: 5.2x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 7.8 months, 2026-04-22 to 2026-12-14 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹272.00 (2026-09-16) is -0.2% against the first ₹272.50 (2026-06-11) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹343.00 (2026-07-06) is 10.3% below the peak ₹382.40 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹341.60 (2026-12-02) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 8 sessions (1.6 weeks) from 2026-12-02 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹308.60 on 2026-12-09, 5.0% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 35.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹308.60 against the base's midpoint ₹327.20 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹308.60 against the 10-week average ₹300.75 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 9.7% from the pivot ₹341.60 (a big base: up to 15.0% allowed) | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +7.1% against the 50-day average on 2026-12-14 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹343.60, +0.6% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 28.9% down from the top, 4.8 months from the start (2026-04-22) to the second bottom (2026-09-16) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 32.2 weeks, 2026-04-22 to 2026-12-11 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 2 down week(s) on 2x+ the 10-week average volume (2026-07-24, 2026-10-23); 0 up week(s) on such volume | ❌ **fail** |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-05-22, 2026-07-24), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 93 then 94 (first third = 100); -12.1% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 31.1% over 40 weeks (2026-01-09 → 2026-10-16) and has improved for 8 weeks since; still 23.9% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock +20.8%, the Nifty 500 +9.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +6.6% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Ascending base | 2026-09-18 | Breakout on 2026-11-08 over the pivot ₹299.30 on volume -92.3% vs normal; last close ₹346.25, +15.7% from the pivot | no | clear uptrend, prior uptrend, higher lows, market pullbacks, breakout volume, rs recovery, rs outperform |
| Double bottom | 2026-08-25 | Breakout on 2026-11-06 over the pivot ₹298.00 on volume -79.9% vs normal; last close ₹346.25, +16.2% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
