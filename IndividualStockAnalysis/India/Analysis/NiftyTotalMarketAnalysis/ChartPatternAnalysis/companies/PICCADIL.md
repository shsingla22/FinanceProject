# PICCADIL — Piccadily Agro Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-07-13 over the pivot ₹678.00 on volume +329.0% vs normal; last close ₹439.45, -35.2% from the pivot — since fallen below the base's last low.** Does not qualify — fails clear uptrend, vs market, base length, shakeout.

**§11:** -35.2% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/PICCADIL.png)

**The market around it.** It ranks 763 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -22.0%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2025-07-02 (1.5 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 2.04x the average day of the 10 weeks before them — heavier — week by week 1.29x → 2.22x → 3.46x (rising), while the price went -15.2%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (180,994 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 233,372 | 1.29x | -3.7% |
| 2026-12-11 | 5 | 401,580 | 2.22x | -6.2% |
| 2026-12-15 (in progress) | 2 | 625,711 | 3.46x | -6.1% |
| **The 3 weeks** | 12 | 368,848 | **2.04x** | **-15.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹439.45 | ₹809.70 | ₹436.20 | 45.7% | ₹529.46 | ₹600.83 | 234,859 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹697.00 | 2026-04-29 | ₹697.00 |
| cup low −20% ₹558.15 | 2026-06-29 | ₹558.15 |
| Pivot | 2026-07-06 | ₹678.00 |
| Breakout | 2026-07-13 | ₹718.90 |
| Last close | 2026-12-15 | ₹439.45 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 13.5% under the year's high ₹805.50 (2025-09-22) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 44.2% from ₹483.45 (2025-05-09) to ₹697.00 (2026-04-29) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 4.9%; the stock's usual weekly range 8.2%); ranges 15.7%, 5.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-05-22) traded 39.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-03); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 19.9% from the left peak ₹697.00 (2026-04-29) to the low ₹558.15 (2026-06-29) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 19.9% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 19.9% against the Nifty 500's 4.7% over the same weeks: 4.2x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 7 of the cup's 10 weekly closes (70.0%) in its lower third (≤ ₹604.43) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.5 months, 2026-04-29 to 2026-07-13 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-07-06 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹638.35 on 2026-07-08, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 87.3% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹638.35 against the base's midpoint ₹627.58 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹638.35 against the 10-week average ₹595.60 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 5.8% from the pivot ₹678.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹678.00 is 2.7% below the left peak ₹697.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +329.0% against the 50-day average on 2026-07-13 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹718.90, +6.0% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 19.9% down from the top, 2.0 months from the start (2026-04-29) to the low (2026-06-29) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 10.0 weeks, 2026-04-29 to 2026-07-10 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-05-15), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 103 (first third = 100); +7.5% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 23.8% over 12 weeks (2025-09-19 → 2025-12-12) and has improved for 30 weeks since; still 6.6% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-07-10: the stock +9.5%, the Nifty 500 -3.1% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +12.5% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-04-28 | Breakout on 2026-07-13 over the pivot ₹697.00 on volume +329.0% vs normal; last close ₹439.45, -37.0% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, on top, market new lows |
| Double bottom | 2026-01-01 | Breakout on 2026-04-27 over the pivot ₹655.00 on volume +43.2% vs normal; last close ₹439.45, -32.9% from the pivot — since fallen below the base's last low (another base of the same kind, from 2025-11-04, broke out the same day) | no | clear uptrend, vs market, second bottom, handle length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
