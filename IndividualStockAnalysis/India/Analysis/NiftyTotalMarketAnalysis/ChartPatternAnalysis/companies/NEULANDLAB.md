# NEULANDLAB — Neuland Laboratories Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-12-14 over the pivot ₹22,670.00 on volume +156.4% vs normal; last close ₹23,290.00, +2.7% from the pivot.** Does not qualify — fails vs market, rs recovery.

**§11:** +2.7% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/NEULANDLAB.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +39.7%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2008-10-13 (18.2 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.09x the average day of the 10 weeks before them — about the same — week by week 0.79x → 1.06x → 1.95x (rising), while the price went +8.7%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (53,726 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 42,187 | 0.79x | +1.9% |
| 2026-12-11 | 5 | 56,897 | 1.06x | +0.6% |
| 2026-12-15 (in progress) | 2 | 104,788 | 1.95x | +5.9% |
| **The 3 weeks** | 12 | 58,750 | **1.09x** | **+8.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹23,290.00 | ₹24,225.00 | ₹11,500.00 | 3.9% | ₹20,835.60 | ₹20,507.77 | 54,515 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹24,225.00 | 2026-09-09 | ₹24,225.00 |
| cup low −25% ₹18,120.00 | 2026-10-23 | ₹18,120.00 |
| Pivot | 2026-12-07 | ₹22,670.00 |
| Breakout | 2026-12-14 | ₹23,110.00 |
| Last close | 2026-12-15 | ₹23,290.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 110.7% from ₹11,500.00 (2026-03-23) to ₹24,225.00 (2026-09-09) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 4.7%; the stock's usual weekly range 7.8%); ranges 10.1%, 5.9%, 4.8%, 6.3%, 6.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 80.6% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 25.2% from the left peak ₹24,225.00 (2026-09-09) to the low ₹18,120.00 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 25.2% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 25.2% against the Nifty 500's 6.7% over the same weeks: 3.8x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 4 of the cup's 10 weekly closes (40.0%) in its lower third (≤ ₹20,155.00) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 3.2 months, 2026-09-09 to 2026-12-14 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-12-07 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹21,305.00 on 2026-12-11, 1.2% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 65.8% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹21,305.00 against the base's midpoint ₹21,172.50 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹21,305.00 against the 10-week average ₹20,595.60 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 6.0% from the pivot ₹22,670.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹22,670.00 is 6.4% below the left peak ₹24,225.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +156.4% against the 50-day average on 2026-12-14 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹23,110.00, +1.9% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 25.2% down from the top, 1.4 months from the start (2026-09-09) to the low (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 12.8 weeks, 2026-09-09 to 2026-12-11 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-16), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 89 then 90 (first third = 100); -11.8% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 18.0% over 8 weeks (2026-09-11 → 2026-11-08) and has improved for 5 weeks since; still 11.8% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock +29.5%, the Nifty 500 +9.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +0.9% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-17 | Breakout on 2026-09-08 over the pivot ₹23,881.00 on volume +22.2% vs normal; last close ₹23,290.00, -2.5% from the pivot (the same base also meets the flat base rules) | no | short advance, second length, market new lows, breakout volume, consolidation |
| Base on top of base | 2026-07-09 | Breakout on 2026-08-06 over the pivot ₹20,099.00 on volume +2127.5% vs normal; last close ₹23,290.00, +15.9% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Cup with handle | 2026-07-09 | Breakout on 2026-07-29 over the pivot ₹19,177.00 on volume -5.9% vs normal; last close ₹23,290.00, +21.4% from the pivot | no | depth, vs market, rounded, base length, shakeout, upper half, no wedge, breakout volume, consolidation |
| Flat base | 2026-05-13 | Breakout on 2026-07-01 over the pivot ₹18,775.00 on volume -27.4% vs normal; last close ₹23,290.00, +24.0% from the pivot | no | clear uptrend, flat depth, breakout volume |
| Cup with handle | 2026-05-13 | Breakout on 2026-06-23 over the pivot ₹17,684.00 on volume +236.5% vs normal; last close ₹23,290.00, +31.7% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, no wedge |
| Base on top of base | 2026-04-17 | Breakout on 2026-05-04 over the pivot ₹15,491.00 on volume +385.2% vs normal; last close ₹23,290.00, +50.3% from the pivot | no | clear uptrend, second length, market new lows, consolidation, rs recovery, rs outperform |
| Flat base | 2026-02-09 | Breakout on 2026-04-09 over the pivot ₹14,170.00 on volume +56.2% vs normal; last close ₹23,290.00, +64.4% from the pivot | no | clear uptrend, flat depth, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
