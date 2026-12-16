# CEATLTD — Ceat Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-12-11 over the pivot ₹3,707.00 on volume +303.1% vs normal; last close ₹3,691.80, -0.4% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, rounded, rs recovery.

**§11:** -0.4% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/CEATLTD.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -4.1%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2008-02-01 (18.9 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.02x the average day of the 10 weeks before them — about the same — week by week 0.72x → 1.20x → 1.31x (rising), while the price went +3.9%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (86,302 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 62,167 | 0.72x | -2.5% |
| 2026-12-11 | 5 | 103,341 | 1.20x | +7.3% |
| 2026-12-15 (in progress) | 2 | 112,686 | 1.31x | -0.6% |
| **The 3 weeks** | 12 | 87,743 | **1.02x** | **+3.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,691.80 | ₹4,128.30 | ₹3,012.60 | 10.6% | ₹3,445.53 | ₹3,453.50 | 93,487 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹3,824.80 | 2026-08-11 | ₹3,824.80 |
| cup low −21% ₹3,012.60 | 2026-10-23 | ₹3,012.60 |
| Pivot | 2026-11-25 | ₹3,707.00 |
| Breakout | 2026-12-11 | ₹3,715.50 |
| Last close | 2026-12-15 | ₹3,691.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 13.8% under the year's high ₹4,438.00 (2025-10-23) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 27.5% from ₹3,000.50 (2025-08-26) to ₹3,824.80 (2026-08-11) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.8%; the stock's usual weekly range 6.4%); ranges 14.1%, 4.3%, 3.6%, 6.6%, 5.9%, 7.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-09) traded 43.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-27); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 21.2% from the left peak ₹3,824.80 (2026-08-11) to the low ₹3,012.60 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 21.2% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 21.2% against the Nifty 500's 9.5% over the same weeks: 2.2x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 4 of the cup's 13 weekly closes (30.8%) in its lower third (≤ ₹3,283.33) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.0 months, 2026-08-11 to 2026-12-11 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 12 sessions (2.4 weeks) from 2026-11-25 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹3,445.00 on 2026-12-07, 1.9% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 57.2% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹3,445.00 against the base's midpoint ₹3,418.70 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹3,445.00 against the 10-week average ₹3,381.69 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 7.1% from the pivot ₹3,707.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹3,707.00 is 3.1% below the left peak ₹3,824.80 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +303.1% against the 50-day average on 2026-12-11 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹3,715.50, +0.2% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 21.2% down from the top, 2.4 months from the start (2026-08-11) to the low (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 16.8 weeks, 2026-08-11 to 2026-12-10 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-01), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 99 (first third = 100); -5.3% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 17.1% over 37 weeks (2026-02-13 → 2026-10-30) and has improved for 6 weeks since; still 12.9% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-10: the stock +14.5%, the Nifty 500 +8.4% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +5.0% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-07-10 | Breakout on 2026-12-11 over the pivot ₹3,707.00 on volume +303.1% vs normal; last close ₹3,691.80, -0.4% from the pivot | no | clear uptrend, vs market, upper half, rs in base, rs recovery |
| Base on top of base | 2026-11-05 | Breakout on 2026-12-11 over the pivot ₹3,707.00 on volume +303.1% vs normal; last close ₹3,691.80, -0.4% from the pivot | no | clear uptrend, prior uptrend, market new lows, rs in base, rs recovery |
| Double bottom | 2026-08-11 | Breakout on 2026-11-05 over the pivot ₹3,432.90 on volume +173.3% vs normal; last close ₹3,691.80, +7.5% from the pivot | no | clear uptrend, prior uptrend, second bottom, rs recovery |
| Double bottom | 2025-10-23 | Breakout on 2026-02-09 over the pivot ₹3,995.00 on volume +129.9% vs normal; last close ₹3,691.80, -7.6% from the pivot | no | vs market, handle length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
