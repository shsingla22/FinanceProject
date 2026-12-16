# SETL — STANDARD ENGNG TCNLGY LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-12-14 over the pivot ₹427.10 on volume +142.2% vs normal; last close ₹465.80, +9.1% from the pivot.** Does not qualify — fails vs market, base length, shakeout, no wedge, consolidation, rs recovery.

**§11:** +9.1% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/SETL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 648). Its size segment is the Nifty Microcap 250. Over the last year: the stock +206.7%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2025-01-13 (1.9 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"). It made its 52-week low ₹104.56 on 2026-03-30, with the Nifty 500 in a correction, and is +345.5% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.01x the average day of the 10 weeks before them — about the same — week by week 0.86x → 0.67x → 2.24x (mixed), while the price went +29.7%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (693,153 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 592,824 | 0.86x | +15.1% |
| 2026-12-11 | 5 | 461,408 | 0.67x | -1.2% |
| 2026-12-15 (in progress) | 2 | 1,550,484 | 2.24x | +14.0% |
| **The 3 weeks** | 12 | 697,677 | **1.01x** | **+29.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹465.80 | ₹476.70 | ₹104.56 | 2.3% | ₹380.99 | ₹326.22 | 690,668 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹426.70 | 2026-11-04 | ₹426.70 |
| cup low −23% ₹330.10 | 2026-11-11 | ₹330.10 |
| Pivot | 2026-12-07 | ₹427.10 |
| Breakout | 2026-12-14 | ₹437.70 |
| Last close | 2026-12-15 | ₹465.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 8.9% under the year's high ₹468.15 (2026-09-11); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 308.1% from ₹104.56 (2026-03-30) to ₹426.70 (2026-11-04) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 6.3%; the stock's usual weekly range 10.6%); ranges 12.3%, 8.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 48.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 22.6% from the left peak ₹426.70 (2026-11-04) to the low ₹330.10 (2026-11-11) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 22.6% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.6% while the Nifty 500 did not fall at all over the same weeks | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 3 of the cup's 5 weekly closes (60.0%) in its lower third (≤ ₹362.30) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 1.3 months, 2026-11-04 to 2026-12-14 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-12-07 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹391.00 on 2026-12-08, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 65.9% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹391.00 against the base's midpoint ₹378.40 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹391.00 against the 10-week average ₹372.08 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 8.5% from the pivot ₹427.10 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹427.10 is -0.1% ABOVE the left peak ₹426.70 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +142.2% against the 50-day average on 2026-12-14 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹437.70, +2.5% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 22.6% down from the top, 0.2 months from the start (2026-11-04) to the low (2026-11-11) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 5.4 weeks, 2026-11-04 to 2026-12-11 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-13), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 112 (first third = 100); +9.2% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 27.5% over 10 weeks (2026-09-11 → 2026-11-20) and has improved for 3 weeks since; still 17.6% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock +165.5%, the Nifty 500 +9.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -6.7% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| High tight flag | 2026-07-03 | Breakout on 2026-08-17 over the pivot ₹307.00 on volume +54.2% vs normal; last close ₹465.80, +51.7% from the pivot (the same base also meets the flat base rules) | no | clear uptrend |
| Cup with handle | 2026-07-03 | Breakout on 2026-08-12 over the pivot ₹298.00 on volume +50.1% vs normal; last close ₹465.80, +56.3% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, handle drop, consolidation |
| Double bottom | 2026-07-03 | Breakout on 2026-08-12 over the pivot ₹298.00 on volume +50.1% vs normal; last close ₹465.80, +56.3% from the pivot | no | clear uptrend, vs market, base length, second bottom, consolidation |
| Cup with handle | 2026-02-10 | Breakout on 2026-06-05 over the pivot ₹145.00 on volume +1196.0% vs normal; last close ₹465.80, +221.2% from the pivot (another base of the same kind, from 2026-05-08, broke out the same day) | no | clear uptrend, prior uptrend, rounded, shakeout, above 10wk, rs recovery, rs outperform |
| Flat base | 2026-04-08 | Breakout on 2026-06-05 over the pivot ₹145.00 on volume +1196.0% vs normal; last close ₹465.80, +221.2% from the pivot | no | clear uptrend, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
