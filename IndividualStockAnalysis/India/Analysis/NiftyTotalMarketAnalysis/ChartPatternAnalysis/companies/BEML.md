# BEML — BEML Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-11-27 over the pivot ₹2,236.00 on volume +2791.0% vs normal; last close ₹2,467.50, +10.4% from the pivot.** Does not qualify — fails vs market, base length, shakeout, upper half, rs in base.

**§11:** +10.3% from the pivot, its RS line at a 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/BEML.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +37.6%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2003-11-05 (23.1 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 5.39x the average day of the 10 weeks before them — heavier — week by week 7.38x → 2.91x → 7.62x (mixed), while the price went +20.2%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (377,325 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 2,785,740 | 7.38x | +14.3% |
| 2026-12-04 | 5 | 1,099,312 | 2.91x | +0.4% |
| 2026-12-08 (in progress) | 2 | 2,875,806 | 7.62x | +4.8% |
| **The 3 weeks** | 11 | 2,035,557 | **5.39x** | **+20.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,467.50 | ₹2,607.00 | ₹1,355.00 | 5.3% | ₹2,100.84 | ₹1,945.95 | 733,091 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹2,205.00 | 2026-09-08 | ₹2,205.00 |
| 1st bottom | 2026-09-16 | ₹1,861.50 |
| middle of the W | 2026-09-18 | ₹2,155.00 |
| 2nd bottom +0.8% | 2026-10-09 | ₹1,875.60 |
| Pivot | 2026-11-11 | ₹2,236.00 |
| Breakout | 2026-11-27 | ₹2,346.10 |
| Last close | 2026-12-08 | ₹2,467.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 3.1% under the year's high ₹2,275.75 (2025-10-24); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 62.7% from ₹1,355.00 (2026-03-30) to ₹2,205.00 (2026-09-08) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.4%; the stock's usual weekly range 7.3%); ranges 10.7%, 10.1%, 12.6%, 13.1%, 5.4%, 16.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-01) traded 45.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13, 2026-11-27); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 15.6% from the peak ₹2,205.00 (2026-09-08) to the low ₹1,861.50 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 15.6% against the Nifty 500's 2.7% over the same weeks: 5.7x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.6 months, 2026-09-08 to 2026-11-27 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹1,875.60 (2026-10-09) is +0.8% against the first ₹1,861.50 (2026-09-16) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹2,155.00 (2026-09-18) is 2.3% below the peak ₹2,205.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹2,236.00 (2026-11-11) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 11 sessions (2.2 weeks) from 2026-11-11 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,996.00 on 2026-11-25, 0.4% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 51.5% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,996.00 against the base's midpoint ₹2,033.25 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,996.00 against the 10-week average ₹1,987.92 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 10.7% from the pivot ₹2,236.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +2791.0% against the 50-day average on 2026-11-27 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹2,346.10, +4.9% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 15.6% down from the top, 1.0 months from the start (2026-09-08) to the second bottom (2026-10-09) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 10.8 weeks, 2026-09-08 to 2026-11-26 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-09-18, 2026-10-09), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 95 (first third = 100); -4.3% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 9.4% under its 52-week high (2026-09-18) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-11-26: the stock +10.6%, the Nifty 500 +5.2% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -4.2% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-09-03 | Breakout on 2026-11-27 over the pivot ₹2,236.00 on volume +2791.0% vs normal; last close ₹2,467.50, +10.4% from the pivot (the same base also meets the ascending base and flat base rules) | no | clear uptrend, three bottoms, rs in base |
| Flat base | 2026-05-08 | Breakout on 2026-09-03 over the pivot ₹2,047.80 on volume +121.9% vs normal; last close ₹2,467.50, +20.5% from the pivot | no | clear uptrend, flat depth, rs recovery |
| Double bottom | 2026-05-08 | Breakout on 2026-08-11 over the pivot ₹1,890.00 on volume +105.5% vs normal; last close ₹2,467.50, +30.6% from the pivot | no | clear uptrend, vs market, second bottom, rs in base, rs recovery |
| Double bottom | 2026-07-13 | Breakout on 2026-08-10 over the pivot ₹1,799.20 on volume +838.7% vs normal; last close ₹2,467.50, +37.1% from the pivot | no | clear uptrend, depth, vs market, base length, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
