# CARTRADE — Cartrade Tech Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-10-12 over the pivot ₹3,127.70 on volume +299.4% vs normal; last close ₹2,532.40, -19.0% from the pivot — since fallen below the base's last low.** Does not qualify — fails vs market, base length, upper half, above 10wk, handle drop.

**§11:** -19.0% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/CARTRADE.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -15.3%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2021-08-20 (5.3 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.58x the average day of the 10 weeks before them — lighter — week by week 0.49x → 0.61x → 0.69x (rising), while the price went -4.6%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (559,845 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 271,777 | 0.49x | -2.7% |
| 2026-12-04 | 5 | 342,684 | 0.61x | -0.4% |
| 2026-12-08 (in progress) | 2 | 388,811 | 0.69x | -1.5% |
| **The 3 weeks** | 11 | 325,286 | **0.58x** | **-4.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,532.40 | ₹3,254.00 | ₹1,600.00 | 22.2% | ₹2,675.39 | ₹2,666.39 | 544,555 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹3,254.00 | 2026-08-27 | ₹3,254.00 |
| 1st bottom | 2026-09-01 | ₹2,940.00 |
| middle of the W | 2026-09-07 | ₹3,250.00 |
| 2nd bottom -2.8% | 2026-09-16 | ₹2,856.70 |
| Pivot | 2026-09-18 | ₹3,127.70 |
| Breakout | 2026-10-12 | ₹3,191.30 |
| Last close | 2026-12-08 | ₹2,532.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 1.1% under the year's high ₹3,290.50 (2025-11-17); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 103.4% from ₹1,600.00 (2026-04-30) to ₹3,254.00 (2026-08-27) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 5.9%; the stock's usual weekly range 9.9%); ranges 10.5%, 7.4%, 9.6%, 6.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-04) traded 74.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 12.2% from the peak ₹3,254.00 (2026-08-27) to the low ₹2,856.70 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 12.2% against the Nifty 500's 4.5% over the same weeks: 2.7x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.5 months, 2026-08-27 to 2026-10-12 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹2,856.70 (2026-09-16) is -2.8% against the first ₹2,940.00 (2026-09-01) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹3,250.00 (2026-09-07) is 0.1% below the peak ₹3,254.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹3,127.70 (2026-09-18) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 15 sessions (3.0 weeks) from 2026-09-18 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹2,739.80 on 2026-10-01, 5.5% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 28.9% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹2,739.80 against the base's midpoint ₹3,055.35 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹2,739.80 against the 10-week average ₹2,928.41 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 12.4% from the pivot ₹3,127.70 | ❌ **fail** |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +299.4% against the 50-day average on 2026-10-12 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹3,191.30, +2.0% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 12.2% down from the top, 0.7 months from the start (2026-08-27) to the second bottom (2026-09-16) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 6.0 weeks, 2026-08-27 to 2026-10-09 — a square box (4–7 weeks, 12.2% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-09-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 101 then 101 (first third = 100); +5.3% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.1% under its 52-week high (2026-09-11) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-10-09: the stock +57.7%, the Nifty 500 -1.2% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +5.3% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-07-14 | Breakout on 2026-08-24 over the pivot ₹3,079.00 on volume -45.9% vs normal; last close ₹2,532.40, -17.8% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume |
| Base on top of base | 2026-05-07 | Breakout on 2026-06-09 over the pivot ₹2,115.00 on volume +196.7% vs normal; last close ₹2,532.40, +19.7% from the pivot | no | clear uptrend, on top, market new lows, consolidation, rs recovery, rs outperform |
| Ascending base | 2026-03-05 | Breakout on 2026-05-07 over the pivot ₹1,895.10 on volume +1201.0% vs normal; last close ₹2,532.40, +33.6% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, three pullbacks, higher lows, market pullbacks, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
