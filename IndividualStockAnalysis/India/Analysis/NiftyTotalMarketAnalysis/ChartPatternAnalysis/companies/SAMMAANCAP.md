# SAMMAANCAP — Sammaan Capital Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 5 sessions; pivot ₹134.73 is 3.2% above the last close ₹130.54.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, consolidation, rs recovery, rs outperform.

![weekly chart with the general market](../charts/SAMMAANCAP.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -7.8%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2013-07-23 (13.4 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 2.28x the average day of the 10 weeks before them — heavier — week by week 1.16x → 3.81x → 1.26x (mixed), while the price went +6.9%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (6,004,874 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 6,962,906 | 1.16x | +0.4% |
| 2026-12-11 | 5 | 22,850,167 | 3.81x | +5.2% |
| 2026-12-15 (in progress) | 2 | 7,579,026 | 1.26x | +1.3% |
| **The 3 weeks** | 12 | 13,685,285 | **2.28x** | **+6.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹130.54 | ₹192.34 | ₹111.42 | 32.1% | ₹126.59 | ₹147.86 | 8,162,483 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹142.00 | 2026-11-16 | ₹142.00 |
| cup low −18% ₹115.78 | 2026-12-02 | ₹115.78 |
| Pivot | 2026-12-09 | ₹134.73 |
| Last close | 2026-12-15 | ₹130.54 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 26.2% under the year's high ₹192.34 (2026-06-05) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 27.4% from ₹111.42 (2026-10-26) to ₹142.00 (2026-11-16) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 5.0%; the stock's usual weekly range 8.3%); ranges 12.4%, 4.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 29.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-11); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 18.5% from the left peak ₹142.00 (2026-11-16) to the low ₹115.78 (2026-12-02) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 18.5% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 18.5% against the Nifty 500's 1.4% over the same weeks: 13.1x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 4 weekly closes (50.0%) in its lower third (≤ ₹124.52) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.0 months, 2026-11-16 to 2026-12-15 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-12-09 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹124.75 on 2026-12-11, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 134.0% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹124.75 against the base's midpoint ₹128.89 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹124.75 against the 10-week average ₹126.18 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 7.4% from the pivot ₹134.73 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹134.73 is 5.1% below the left peak ₹142.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 18.5% down from the top, 0.5 months from the start (2026-11-16) to the low (2026-12-02) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.2 weeks, 2026-11-16 to 2026-12-15 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 101 then 105 (first third = 100); +4.0% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 37.9% over 26 weeks (2026-06-05 → 2026-12-04) and has improved for 2 weeks since; still 34.2% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -27.8%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -5.3% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-16 | Flat base forming for 21 sessions; pivot ₹142.00 is 8.8% above the last close ₹130.54 | no | clear uptrend, prior uptrend, flat length, flat depth, consolidation, rs recovery, rs outperform |
| Double bottom | 2025-11-03 | Breakout on 2026-05-25 over the pivot ₹162.00 on volume +129.1% vs normal; last close ₹130.54, -19.4% from the pivot | no | base length, second bottom, middle, rs outperform |
| Base on top of base | 2026-03-30 | Breakout on 2026-05-22 over the pivot ₹158.60 on volume +132.7% vs normal; last close ₹130.54, -17.7% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, market new lows, rs outperform |
| Double bottom | 2026-04-16 | Breakout on 2026-05-21 over the pivot ₹153.00 on volume +636.4% vs normal; last close ₹130.54, -14.7% from the pivot | no | clear uptrend, vs market, base length, rs in base, rs outperform |
| Double bottom | 2026-02-25 | Breakout on 2026-03-30 over the pivot ₹149.20 on volume +101.1% vs normal; last close ₹130.54, -12.5% from the pivot | no | clear uptrend, base length, second bottom, consolidation |
| Flat base | 2026-01-05 | Breakout on 2026-02-20 over the pivot ₹152.38 on volume +24.5% vs normal; last close ₹130.54, -14.3% from the pivot — since fallen below the base's last low | no | clear uptrend, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
