# YESBANK — Yes Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-06-15 over the pivot ₹23.77 on volume +33.7% vs normal; last close ₹17.73, -25.4% from the pivot — since fallen below the base's last low.** Does not qualify — fails rounded, shakeout, breakout volume.

**§11:** -25.4% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/YESBANK.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -21.9%, Nifty 500 +2.0%, Nifty Midcap 150 +2.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2005-07-12 (21.4 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.63x the average day of the 10 weeks before them — lighter — week by week 0.80x → 0.60x → 0.40x (falling), while the price went -1.0%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (144,980,277 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 115,442,430 | 0.80x | -0.6% |
| 2026-12-04 | 5 | 86,872,192 | 0.60x | -1.1% |
| 2026-12-08 (in progress) | 2 | 57,451,182 | 0.40x | +0.7% |
| **The 3 weeks** | 11 | 91,912,095 | **0.63x** | **-1.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹17.73 | ₹25.78 | ₹15.10 | 31.2% | ₹17.47 | ₹21.21 | 142,077,943 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹23.99 | 2026-01-19 | ₹23.99 |
| cup low −28% ₹17.20 | 2026-03-30 | ₹17.20 |
| Pivot | 2026-06-01 | ₹23.77 |
| Breakout | 2026-06-15 | ₹23.78 |
| Last close | 2026-12-08 | ₹17.73 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 1.3% under the year's high ₹24.30 (2025-10-10); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 49.8% from ₹16.02 (2025-03-12) to ₹23.99 (2026-01-19) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.1%; the stock's usual weekly range 5.1%); ranges 14.3%, 5.9%, 6.4%, 6.7%, 6.7%, 6.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-02) traded 72.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-05-08); 1 such down week(s) (2026-04-24) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 28.3% from the left peak ₹23.99 (2026-01-19) to the low ₹17.20 (2026-03-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 28.3% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 28.3% against the Nifty 500's 13.7% over the same weeks: 2.1x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 5 of the cup's 16 weekly closes (31.2%) in its lower third (≤ ₹19.46) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.8 months, 2026-01-19 to 2026-06-15 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 10 sessions (2.0 weeks) from 2026-06-01 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹22.18 on 2026-06-11, 0.1% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 82.2% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹22.18 against the base's midpoint ₹20.59 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹22.18 against the 10-week average ₹21.46 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs rising | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 6.7% from the pivot ₹23.77 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹23.77 is 0.9% below the left peak ₹23.99 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +33.7% against the 50-day average on 2026-06-15 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹23.78, +0.0% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 28.3% down from the top, 2.3 months from the start (2026-01-19) to the low (2026-03-30) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 19.6 weeks, 2026-01-19 to 2026-06-12 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-03-13), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 109 (first third = 100); +10.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 1.8% under its 52-week high (2026-06-05) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-06-12: the stock +1.9%, the Nifty 500 -5.2% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +15.9% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-05-11 | Breakout on 2026-06-15 over the pivot ₹23.77 on volume +33.7% vs normal; last close ₹17.73, -25.4% from the pivot — since fallen below the base's last low | no | clear uptrend, flat length, breakout volume |
| Double bottom | 2025-10-10 | Breakout on 2026-01-07 over the pivot ₹23.47 on volume +129.7% vs normal; last close ₹17.73, -24.5% from the pivot | no | vs market, rs in base |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
