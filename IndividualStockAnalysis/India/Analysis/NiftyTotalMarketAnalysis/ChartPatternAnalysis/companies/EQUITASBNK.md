# EQUITASBNK — Equitas Small Finance Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-08-20 over the pivot ₹76.90 on volume -6.3% vs normal; last close ₹48.85, -36.5% from the pivot — since fallen below the base's last low.** Does not qualify — fails vs market, base length, second bottom, shakeout, upper half, above 10wk, no wedge, breakout volume, rs in base.

**§11:** -36.5% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/EQUITASBNK.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -22.8%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2020-11-02 (6.1 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.98x the average day of the 10 weeks before them — about the same — week by week 0.57x → 1.28x → 1.03x (mixed), while the price went -15.4%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (11,918,908 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 6,824,553 | 0.57x | -6.4% |
| 2026-12-04 | 5 | 15,255,423 | 1.28x | -7.5% |
| 2026-12-08 (in progress) | 2 | 12,239,484 | 1.03x | -2.3% |
| **The 3 weeks** | 11 | 11,641,299 | **0.98x** | **-15.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹48.85 | ₹83.90 | ₹47.32 | 41.8% | ₹57.95 | ₹68.79 | 13,447,692 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹83.90 | 2026-07-15 | ₹83.90 |
| 1st bottom | 2026-07-23 | ₹75.75 |
| middle of the W | 2026-07-27 | ₹80.29 |
| 2nd bottom -4.4% | 2026-08-10 | ₹72.40 |
| Pivot | 2026-08-10 | ₹76.90 |
| Breakout | 2026-08-20 | ₹76.99 |
| Last close | 2026-12-08 | ₹48.85 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 67.8% from ₹50.00 (2025-09-01) to ₹83.90 (2026-07-15) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 4.1%; the stock's usual weekly range 6.8%); ranges 6.0%, 7.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-14) traded 52.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 13.7% from the peak ₹83.90 (2026-07-15) to the low ₹72.40 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 13.7% against the Nifty 500's 1.9% over the same weeks: 7.3x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.2 months, 2026-07-15 to 2026-08-20 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹72.40 (2026-08-10) is -4.4% against the first ₹75.75 (2026-07-23) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹80.29 (2026-07-27) is 4.3% below the peak ₹83.90 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹76.90 (2026-08-10) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 8 sessions (1.6 weeks) from 2026-08-10 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹73.26 on 2026-08-17, -1.2% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 26.7% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹73.26 against the base's midpoint ₹78.15 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹73.26 against the 10-week average ₹76.69 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 4.7% from the pivot ₹76.90 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | -6.3% against the 50-day average on 2026-08-20 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹76.99, +0.1% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 13.7% down from the top, 0.9 months from the start (2026-07-15) to the second bottom (2026-08-10) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 5.2 weeks, 2026-07-15 to 2026-08-19 — a square box (4–7 weeks, 13.7% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-07-31), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 94 (first third = 100); -4.1% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 9.3% under its 52-week high (2026-07-10) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-08-19: the stock +8.4%, the Nifty 500 -1.1% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -9.3% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-06-15 | Breakout on 2026-07-10 over the pivot ₹80.14 on volume +83.9% vs normal; last close ₹48.85, -39.0% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | second length, market new lows, consolidation |
| Flat base | 2026-05-04 | Breakout on 2026-06-08 over the pivot ₹74.60 on volume +138.8% vs normal; last close ₹48.85, -34.5% from the pivot — since fallen below the base's last low | no | flat length |
| Cup with handle | 2025-07-01 | Breakout on 2026-01-05 over the pivot ₹66.62 on volume +155.1% vs normal; last close ₹48.85, -26.7% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, upper half, above 10wk, rs recovery, rs outperform |
| Flat base | 2025-11-24 | Breakout on 2026-01-05 over the pivot ₹66.62 on volume +155.1% vs normal; last close ₹48.85, -26.7% from the pivot — since fallen below the base's last low | no | clear uptrend, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
