# VEDL — Vedanta Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 26 sessions; pivot ₹265.41 is 15.1% above the last close ₹230.59.** Does not qualify — fails clear uptrend, vs market, rounded, upper half, above 10wk, handle drop, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/VEDL.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +19.4%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1998-05-13 (28.6 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.86x the average day of the 10 weeks before them — about the same — week by week 0.97x → 0.83x → 0.65x (falling), while the price went -6.0%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (10,964,794 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 10,603,223 | 0.97x | -3.0% |
| 2026-12-11 | 5 | 9,155,406 | 0.83x | -1.6% |
| 2026-12-15 (in progress) | 2 | 7,133,660 | 0.65x | -1.5% |
| **The 3 weeks** | 12 | 9,421,706 | **0.86x** | **-6.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹230.59 | ₹360.00 | ₹187.98 | 35.9% | ₹241.70 | ₹266.77 | 11,124,867 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹291.00 | 2026-08-27 | ₹291.00 |
| cup low −24% ₹221.60 | 2026-10-26 | ₹221.60 |
| Pivot | 2026-11-08 | ₹265.41 |
| Last close | 2026-12-15 | ₹230.59 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 19.2% under the year's high ₹360.00 (2026-05-29) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 85.2% from ₹157.16 (2025-08-29) to ₹291.00 (2026-08-27) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 4.0%; the stock's usual weekly range 6.7%); ranges 3.2%, 10.9%, 6.6%, 5.5%, 7.6%, 2.4% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 78.6% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 23.8% from the left peak ₹291.00 (2026-08-27) to the low ₹221.60 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 23.8% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 23.8% against the Nifty 500's 8.9% over the same weeks: 2.7x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 11 weekly closes (18.2%) in its lower third (≤ ₹244.73) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 3.6 months, 2026-08-27 to 2026-12-15 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 26 sessions (5.2 weeks) from 2026-11-08 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹229.00 on 2026-12-15, 11.3% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 72.8% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹229.00 against the base's midpoint ₹256.30 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹229.00 against the 10-week average ₹241.70 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 13.7% from the pivot ₹265.41 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹265.41 is 8.8% below the left peak ₹291.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 23.8% down from the top, 2.0 months from the start (2026-08-27) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 15.0 weeks, 2026-08-27 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 84 (first third = 100); -22.1% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 38.8% over 29 weeks (2026-05-29 → 2026-12-15) and has improved for 0 weeks since; still 38.8% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -23.8%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -14.2% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-08 | Right side of the W forming for 26 sessions; pivot ₹248.88 is 7.9% above the last close ₹230.59 | no | clear uptrend, vs market, base length, rs in base, rs recovery, rs outperform |
| Flat base | 2026-11-08 | Flat base forming for 26 sessions; pivot ₹265.41 is 15.1% above the last close ₹230.59 | no | clear uptrend, sideways, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-04-16 | Breakout on 2026-05-05 over the pivot ₹297.49 on volume +55.7% vs normal; last close ₹230.59, -22.5% from the pivot — since fallen below the base's last low (the same base also meets the ascending base rules) | no | second length, market new lows, consolidation |
| Flat base | 2026-03-11 | Breakout on 2026-04-10 over the pivot ₹278.22 on volume -9.9% vs normal; last close ₹230.59, -17.1% from the pivot — since fallen below the base's last low | no | flat length, breakout volume, consolidation |
| Base on top of base | 2026-02-11 | Breakout on 2026-02-25 over the pivot ₹265.31 on volume +39.8% vs normal; last close ₹230.59, -13.1% from the pivot — since fallen below the base's last low | no | second length, market new lows, breakout volume, consolidation |
| Cup with handle | 2026-01-29 | Breakout on 2026-02-11 over the pivot ₹261.94 on volume -38.3% vs normal; last close ₹230.59, -12.0% from the pivot — since fallen below the base's last low | no | vs market, rounded, base length, upper half, no wedge, breakout volume, consolidation |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
