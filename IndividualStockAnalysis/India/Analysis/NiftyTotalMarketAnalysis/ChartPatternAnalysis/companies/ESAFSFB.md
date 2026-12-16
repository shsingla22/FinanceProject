# ESAFSFB — ESAF SMALL FINANCE BANK L

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 12 sessions; pivot ₹44.45 is 10.5% above the last close ₹40.22.** Does not qualify — fails vs market, rounded, base length, upper half, above 10wk, consolidation, rs in base, rs recovery.

![weekly chart with the general market](../charts/ESAFSFB.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,147). It ranks 1,147 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +60.6%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2023-11-10 (3.1 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.81x the average day of the 10 weeks before them — about the same — week by week 1.18x → 0.61x → 0.41x (falling), while the price went -5.7%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (963,912 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 1,134,028 | 1.18x | +0.4% |
| 2026-12-11 | 5 | 590,199 | 0.61x | -3.6% |
| 2026-12-15 (in progress) | 2 | 392,918 | 0.41x | -2.5% |
| **The 3 weeks** | 12 | 783,914 | **0.81x** | **-5.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹40.22 | ₹48.40 | ₹19.78 | 16.9% | ₹42.62 | ₹39.39 | 896,570 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹48.40 | 2026-11-17 | ₹48.40 |
| cup low −20% ₹38.75 | 2026-11-26 | ₹38.75 |
| Pivot | 2026-11-30 | ₹44.45 |
| Last close | 2026-12-15 | ₹40.22 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 144.7% from ₹19.78 (2026-03-30) to ₹48.40 (2026-11-17) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 5.2%; the stock's usual weekly range 8.6%); ranges 8.7%, 5.2%, 4.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-04) traded 87.2% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-11-27) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 19.9% from the left peak ₹48.40 (2026-11-17) to the low ₹38.75 (2026-11-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 19.9% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 19.9% against the Nifty 500's 1.4% over the same weeks: 14.1x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 0 of the cup's 3 weekly closes (0.0%) in its lower third (≤ ₹41.97) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.9 months, 2026-11-17 to 2026-12-15 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 12 sessions (2.4 weeks) from 2026-11-30 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹39.75 on 2026-12-15, 2.4% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 40.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹39.75 against the base's midpoint ₹43.58 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹39.75 against the 10-week average ₹42.62 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 10.6% from the pivot ₹44.45 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹44.45 is 8.2% below the left peak ₹48.40 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 19.9% down from the top, 0.3 months from the start (2026-11-17) to the low (2026-11-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.0 weeks, 2026-11-17 to 2026-12-15 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 91 (first third = 100); -10.5% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 16.4% over 9 weeks (2026-10-16 → 2026-12-15) and has improved for 0 weeks since; still 16.4% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +38.2%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -8.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-17 | Right side of the W forming for 20 sessions; pivot ₹44.45 is 10.5% above the last close ₹40.22 | no | vs market, base length, second bottom, consolidation, rs in base, rs recovery |
| Flat base | 2026-11-17 | Flat base forming for 20 sessions; pivot ₹48.40 is 20.3% above the last close ₹40.22 | no | flat length, flat depth, sideways, consolidation, rs in base, rs recovery |
| Base on top of base | 2026-07-31 | Breakout on 2026-11-13 over the pivot ₹46.00 on volume +203.7% vs normal; last close ₹40.22, -12.6% from the pivot (the same base also meets the flat base rules) | no | three bottoms |
| Base on top of base | 2026-06-19 | Breakout on 2026-07-24 over the pivot ₹37.40 on volume +530.8% vs normal; last close ₹40.22, +7.5% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, short advance, market new lows |
| Base on top of base | 2026-05-11 | Breakout on 2026-06-19 over the pivot ₹34.40 on volume +1470.0% vs normal; last close ₹40.22, +16.9% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, short advance, market new lows, consolidation, rs recovery |
| Double bottom | 2026-05-11 | Breakout on 2026-06-16 over the pivot ₹29.76 on volume +1960.3% vs normal; last close ₹40.22, +35.1% from the pivot | no | clear uptrend, vs market, base length, rs recovery |
| Flat base | 2026-04-06 | Breakout on 2026-04-28 over the pivot ₹24.53 on volume +78.7% vs normal; last close ₹40.22, +64.0% from the pivot | no | clear uptrend, prior uptrend, flat length, consolidation, rs recovery, rs outperform |
| Cup with handle | 2025-09-17 | Breakout on 2026-01-16 over the pivot ₹27.68 on volume +1054.1% vs normal; last close ₹40.22, +45.3% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, upper half, above 10wk, rs in base, rs recovery, rs outperform |
| Double bottom | 2025-09-17 | Breakout on 2026-01-16 over the pivot ₹27.68 on volume +1054.1% vs normal; last close ₹40.22, +45.3% from the pivot | no | clear uptrend, prior uptrend, vs market, second bottom, upper half, above 10wk, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
