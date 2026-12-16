# ENDURANCE — Endurance Technologies Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-12-11 over the pivot ₹2,720.00 on volume +15.9% vs normal; last close ₹3,022.30, +11.1% from the pivot.** Does not qualify — fails vs market, rounded, upper half, breakout volume, rs in base, rs recovery, rs outperform.

**§11:** +11.1% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/ENDURANCE.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +15.2%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2016-10-19 (10.2 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"). It made its 52-week low ₹2,142.80 on 2026-04-02, with the Nifty 500 in a correction, and is +41.0% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 3.93x the average day of the 10 weeks before them — heavier — week by week 1.21x → 1.19x → 17.60x (mixed), while the price went +16.8%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (113,329 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 137,208 | 1.21x | -2.2% |
| 2026-12-11 | 5 | 134,386 | 1.19x | +9.0% |
| 2026-12-15 (in progress) | 2 | 1,994,190 | 17.60x | +9.6% |
| **The 3 weeks** | 12 | 445,529 | **3.93x** | **+16.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,022.30 | ₹3,072.00 | ₹2,142.80 | 1.6% | ₹2,544.45 | ₹2,654.12 | 195,578 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹3,072.00 | 2026-08-21 | ₹3,072.00 |
| cup low −28% ₹2,202.00 | 2026-10-26 | ₹2,202.00 |
| Pivot | 2026-11-26 | ₹2,720.00 |
| Breakout | 2026-12-11 | ₹2,757.80 |
| Last close | 2026-12-15 | ₹3,022.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 0.3% under the year's high ₹3,079.90 (2025-09-09); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 43.4% from ₹2,142.80 (2026-04-02) to ₹3,072.00 (2026-08-21) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 4.2%; the stock's usual weekly range 7.0%); ranges 8.0%, 5.9%, 10.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 57.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-27); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 28.3% from the left peak ₹3,072.00 (2026-08-21) to the low ₹2,202.00 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 28.3% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 28.3% against the Nifty 500's 9.2% over the same weeks: 3.1x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 4 of the cup's 15 weekly closes (26.7%) in its lower third (≤ ₹2,492.00) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 3.7 months, 2026-08-21 to 2026-12-11 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 11 sessions (2.2 weeks) from 2026-11-26 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹2,487.00 on 2026-12-07, 2.9% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 94.6% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹2,487.00 against the base's midpoint ₹2,637.00 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹2,487.00 against the 10-week average ₹2,457.73 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 8.6% from the pivot ₹2,720.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹2,720.00 is 11.5% below the left peak ₹3,072.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +15.9% against the 50-day average on 2026-12-11 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹2,757.80, +1.4% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 28.3% down from the top, 2.2 months from the start (2026-08-21) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 15.2 weeks, 2026-08-21 to 2026-12-10 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-09), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 90 then 89 (first third = 100); -14.2% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 19.4% over 10 weeks (2026-08-21 → 2026-10-30) and has improved for 6 weeks since; still 14.2% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-10: the stock +6.5%, the Nifty 500 +8.4% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +6.5% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-06-01 | Breakout on 2026-08-04 over the pivot ₹2,835.30 on volume +73.7% vs normal; last close ₹3,022.30, +6.6% from the pivot | no | clear uptrend, rs recovery |
| Cup with handle | 2026-06-01 | Breakout on 2026-07-30 over the pivot ₹2,799.00 on volume +53.5% vs normal; last close ₹3,022.30, +8.0% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, rs recovery |
| Flat base | 2026-01-12 | Breakout on 2026-02-24 over the pivot ₹2,631.80 on volume +259.4% vs normal; last close ₹3,022.30, +14.8% from the pivot | no | clear uptrend, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
