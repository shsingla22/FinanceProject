# BECTORFOOD — Mrs. Bectors Food Specialities Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-08-07 over the pivot ₹219.61 on volume +16.9% vs normal; last close ₹236.32, +7.6% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, vs market, middle, shakeout, upper half, no wedge, breakout volume, rs in base, rs recovery, rs outperform.

**§11:** +7.6% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/BECTORFOOD.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -7.8%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2020-12-24 (6.0 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.98x the average day of the 10 weeks before them — about the same — week by week 0.67x → 0.76x → 2.16x (rising), while the price went +6.7%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,196,021 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 796,162 | 0.67x | +3.3% |
| 2026-12-04 | 5 | 905,286 | 0.76x | -2.3% |
| 2026-12-08 (in progress) | 2 | 2,583,746 | 2.16x | +5.7% |
| **The 3 weeks** | 11 | 1,170,779 | **0.98x** | **+6.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹236.32 | ₹279.90 | ₹165.00 | 15.6% | ₹211.91 | ₹207.14 | 1,151,579 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹257.62 | 2026-02-03 | ₹257.62 |
| 1st bottom | 2026-03-16 | ₹174.38 |
| middle of the W | 2026-04-22 | ₹213.48 |
| 2nd bottom -3.3% | 2026-06-08 | ₹168.60 |
| Pivot | 2026-07-21 | ₹219.61 |
| Breakout | 2026-08-07 | ₹224.40 |
| Last close | 2026-12-08 | ₹236.32 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 22.7% under the year's high ₹333.42 (2025-02-01) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 23.5% from ₹208.67 (2026-01-21) to ₹257.62 (2026-02-03) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.2%; the stock's usual weekly range 7.0%); ranges 5.4%, 9.0%, 21.2%, 16.7%, 7.0%, 8.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-02) traded 13.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-06-12, 2026-07-17, 2026-07-24); 1 such down week(s) (2026-07-10) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 34.6% from the peak ₹257.62 (2026-02-03) to the low ₹168.60 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 34.6% against the Nifty 500's 13.7% over the same weeks: 2.5x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 6.1 months, 2026-02-03 to 2026-08-07 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹168.60 (2026-06-08) is -3.3% against the first ₹174.38 (2026-03-16) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹213.48 (2026-04-22) is 17.1% below the peak ₹257.62 | ❌ **fail** |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹219.61 (2026-07-21) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 13 sessions (2.6 weeks) from 2026-07-21 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹196.51 on 2026-07-23, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 36.0% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹196.51 against the base's midpoint ₹213.11 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹196.51 against the 10-week average ₹181.03 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 10.5% from the pivot ₹219.61 (a big base: up to 15.0% allowed) | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +16.9% against the 50-day average on 2026-08-07 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹224.40, +2.2% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 34.6% down from the top, 4.1 months from the start (2026-02-03) to the second bottom (2026-06-08) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 25.0 weeks, 2026-02-03 to 2026-08-06 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-07-10); 3 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-03-13), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 92 then 92 (first third = 100); -6.3% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 41.6% over 44 weeks (2025-09-05 → 2026-07-10) and has improved for 4 weeks since; still 28.6% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-08-06: the stock -4.6%, the Nifty 500 +4.9% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +12.2% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-20 | Breakout on 2026-08-07 over the pivot ₹219.61 on volume +16.9% vs normal; last close ₹236.32, +7.6% from the pivot (the same base also meets the ascending base rules) | no | clear uptrend, prior uptrend, second length, market new lows, breakout volume, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-04-22 | Breakout on 2026-07-16 over the pivot ₹191.69 on volume +6242.1% vs normal; last close ₹236.32, +23.3% from the pivot | no | clear uptrend, prior uptrend, vs market, heavy selling, rs in base, rs recovery, rs outperform |
| Flat base | 2026-06-22 | Breakout on 2026-07-16 over the pivot ₹191.69 on volume +6242.1% vs normal; last close ₹236.32, +23.3% from the pivot | no | clear uptrend, prior uptrend, flat length, sideways, consolidation, heavy selling, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
