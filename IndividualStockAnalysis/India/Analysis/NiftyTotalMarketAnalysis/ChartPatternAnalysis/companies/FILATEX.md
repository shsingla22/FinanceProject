# FILATEX — FILATEX INDIA LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-09-11 over the pivot ₹80.47 on volume +637.7% vs normal; last close ₹112.74, +40.1% from the pivot.** Does not qualify — fails vs market, rounded, base length, upper half, above 10wk, consolidation, rs in base.

**§11:** +40.1% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/FILATEX.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 859). It ranks 859 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +120.7%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2011-08-29 (15.3 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.94x the average day of the 10 weeks before them — about the same — week by week 1.21x → 0.79x → 0.62x (falling), while the price went +0.2%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (3,595,386 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 4,345,923 | 1.21x | -0.3% |
| 2026-12-11 | 5 | 2,848,083 | 0.79x | +3.0% |
| 2026-12-15 (in progress) | 2 | 2,217,998 | 0.62x | -2.5% |
| **The 3 weeks** | 12 | 3,367,169 | **0.94x** | **+0.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹112.74 | ₹123.03 | ₹36.26 | 8.4% | ₹104.70 | ₹84.97 | 2,747,527 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹87.27 | 2026-08-18 | ₹87.27 |
| cup low −19% ₹70.74 | 2026-08-26 | ₹70.74 |
| Pivot | 2026-08-27 | ₹80.47 |
| Breakout | 2026-09-11 | ₹87.41 |
| Last close | 2026-12-15 | ₹112.74 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 140.7% from ₹36.26 (2026-03-30) to ₹87.27 (2026-08-18) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 5.5%; the stock's usual weekly range 9.2%); ranges 17.4%, 8.2%, 19.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-28) traded 124.9% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-11); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 18.9% from the left peak ₹87.27 (2026-08-18) to the low ₹70.74 (2026-08-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 18.9% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 18.9% against the Nifty 500's 0.4% over the same weeks: 51.6x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 0 of the cup's 2 weekly closes (0.0%) in its lower third (≤ ₹76.25) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.8 months, 2026-08-18 to 2026-09-11 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 11 sessions (2.2 weeks) from 2026-08-27 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹72.10 on 2026-09-02, 3.4% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 18.3% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹72.10 against the base's midpoint ₹79.00 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹72.10 against the 10-week average ₹73.71 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 10.4% from the pivot ₹80.47 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹80.47 is 7.8% below the left peak ₹87.27 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +637.7% against the 50-day average on 2026-09-11 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹87.41, +8.6% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 18.9% down from the top, 0.3 months from the start (2026-08-18) to the low (2026-08-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.6 weeks, 2026-08-18 to 2026-09-10 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-08-28), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 97 (first third = 100); -5.9% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 5.9% under its 52-week high (2026-08-21) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-09-10: the stock +90.9%, the Nifty 500 +4.1% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +6.0% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-08-18 | Breakout on 2026-09-11 over the pivot ₹87.27 on volume +637.7% vs normal; last close ₹112.74, +29.2% from the pivot | no | flat length, flat depth, sideways, consolidation, rs in base |
| Base on top of base | 2026-06-05 | Breakout on 2026-07-03 over the pivot ₹55.80 on volume +297.9% vs normal; last close ₹112.74, +102.0% from the pivot | no | clear uptrend, second length, market new lows, consolidation, rs recovery |
| Cup with handle | 2026-02-09 | Breakout on 2026-06-05 over the pivot ₹49.20 on volume +463.9% vs normal; last close ₹112.74, +129.1% from the pivot | no | clear uptrend, shakeout, no wedge, rs recovery, rs outperform |
| Flat base | 2026-04-29 | Breakout on 2026-06-05 over the pivot ₹49.20 on volume +463.9% vs normal; last close ₹112.74, +129.1% from the pivot | no | clear uptrend, prior uptrend, flat depth, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
