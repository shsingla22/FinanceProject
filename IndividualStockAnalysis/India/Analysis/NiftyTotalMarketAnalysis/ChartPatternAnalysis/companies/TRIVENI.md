# TRIVENI — Triveni Engineering & Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-12-04 over the pivot ₹256.84 on volume +472.0% vs normal; last close ₹271.58, +5.7% from the pivot.** Does not qualify — fails clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop, rs in base, rs recovery.

**§11:** +5.7% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/TRIVENI.png)

**The market around it.** It ranks 803 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +26.0%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2005-12-13 (21.0 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 2.24x the average day of the 10 weeks before them — heavier — week by week 1.06x → 2.66x → 3.58x (rising), while the price went +16.7%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (788,562 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 835,031 | 1.06x | +2.4% |
| 2026-12-04 | 5 | 2,096,926 | 2.66x | +11.6% |
| 2026-12-08 (in progress) | 2 | 2,823,392 | 3.58x | +2.2% |
| **The 3 weeks** | 11 | 1,770,140 | **2.24x** | **+16.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹271.58 | ₹314.90 | ₹195.29 | 13.8% | ₹244.33 | ₹250.80 | 1,007,780 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹260.91 | 2026-10-14 | ₹260.91 |
| cup low −15% ₹222.22 | 2026-10-26 | ₹222.22 |
| Pivot | 2026-11-03 | ₹256.84 |
| Breakout | 2026-12-04 | ₹265.84 |
| Last close | 2026-12-08 | ₹271.58 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 17.1% under the year's high ₹314.90 (2026-08-20) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 33.6% from ₹195.29 (2026-01-21) to ₹260.91 (2026-10-14) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 4.4%; the stock's usual weekly range 7.3%); ranges 13.4%, 6.9%, 9.8%, 6.3%, 16.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 39.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-12-04); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 14.8% from the left peak ₹260.91 (2026-10-14) to the low ₹222.22 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 14.8% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.8% against the Nifty 500's 3.8% over the same weeks: 3.9x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 4 weekly closes (50.0%) in its lower third (≤ ₹235.12) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.7 months, 2026-10-14 to 2026-12-04 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 22 sessions (4.4 weeks) from 2026-11-03 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹225.90 on 2026-11-23, 5.9% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 43.6% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹225.90 against the base's midpoint ₹241.56 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹225.90 against the 10-week average ₹237.99 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 12.0% from the pivot ₹256.84 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹256.84 is 1.6% below the left peak ₹260.91 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +472.0% against the 50-day average on 2026-12-04 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹265.84, +3.5% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.8% down from the top, 0.4 months from the start (2026-10-14) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 7.0 weeks, 2026-10-14 to 2026-12-03 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 94 (first third = 100); -9.8% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 23.0% over 13 weeks (2026-08-21 → 2026-11-20) and has improved for 2 weeks since; still 19.2% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-03: the stock +9.5%, the Nifty 500 +7.1% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -4.5% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-10-14 | Breakout on 2026-12-04 over the pivot ₹256.84 on volume +472.0% vs normal; last close ₹271.58, +5.7% from the pivot | no | clear uptrend, vs market, base length, second bottom, rs in base, rs recovery |
| Ascending base | 2026-09-25 | Breakout on 2026-12-04 over the pivot ₹260.91 on volume +472.0% vs normal; last close ₹271.58, +4.1% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, three pullbacks, higher lows, market pullbacks, rs in base, rs recovery |
| Ascending base | 2026-01-30 | Breakout on 2026-08-19 over the pivot ₹284.59 on volume +87.6% vs normal; last close ₹271.58, -4.6% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks |
| Cup with handle | 2026-04-23 | Breakout on 2026-07-01 over the pivot ₹261.68 on volume +746.5% vs normal; last close ₹271.58, +3.8% from the pivot | no | vs market, base length, shakeout |
| Base on top of base | 2026-04-23 | Breakout on 2026-07-01 over the pivot ₹267.52 on volume +746.5% vs normal; last close ₹271.58, +1.5% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, on top, market new lows |
| Saucer with handle | 2025-05-28 | Breakout on 2026-04-23 over the pivot ₹258.05 on volume +147.2% vs normal; last close ₹271.58, +5.2% from the pivot | no | clear uptrend, saucer shallow, vs market, shakeout, upper half, above 10wk, no wedge, three bottoms, rs recovery |
| Base on top of base | 2026-02-10 | Breakout on 2026-04-23 over the pivot ₹258.05 on volume +147.2% vs normal; last close ₹271.58, +5.2% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top, rs recovery |
| Cup with handle | 2025-12-29 | Breakout on 2026-02-10 over the pivot ₹239.05 on volume -25.8% vs normal; last close ₹271.58, +13.6% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume, consolidation, rs recovery |
| Double bottom | 2025-05-28 | Breakout on 2026-02-10 over the pivot ₹239.05 on volume -25.8% vs normal; last close ₹271.58, +13.6% from the pivot | no | clear uptrend, vs market, base length, shakeout, upper half, above 10wk, no wedge, breakout volume, rs recovery |
| Cup with handle | 2025-09-02 | Breakout on 2025-12-22 over the pivot ₹233.09 on volume +131.0% vs normal; last close ₹271.58, +16.5% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, rounded, handle length, upper half, above 10wk, rs in base, rs recovery, rs outperform |
| Flat base | 2025-07-22 | Breakout on 2025-12-22 over the pivot ₹234.93 on volume +131.0% vs normal; last close ₹271.58, +15.6% from the pivot | no | clear uptrend, prior uptrend, three bottoms, rs recovery, rs outperform |
| Base on top of base | 2025-11-12 | Breakout on 2025-12-22 over the pivot ₹233.05 on volume +131.0% vs normal; last close ₹271.58, +16.5% from the pivot | no | clear uptrend, prior uptrend, market new lows, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
