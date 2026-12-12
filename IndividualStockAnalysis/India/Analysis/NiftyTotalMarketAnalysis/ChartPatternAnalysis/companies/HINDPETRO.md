# HINDPETRO — Hindustan Petroleum Corporation Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 19 sessions; pivot ₹404.60 is 4.3% above the last close ₹388.00.** Does not qualify — fails clear uptrend, prior uptrend, rs recovery, rs outperform.

![weekly chart with the general market](../charts/HINDPETRO.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -13.9%, Nifty 500 +2.0%, Nifty Midcap 150 +2.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1998-06-17 (28.5 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.78x the average day of the 10 weeks before them — about the same — week by week 0.78x → 0.80x → 0.70x (mixed), while the price went -2.1%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (5,269,235 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 4,131,010 | 0.78x | -2.6% |
| 2026-12-04 | 5 | 4,239,257 | 0.80x | -1.6% |
| 2026-12-08 (in progress) | 2 | 3,677,372 | 0.70x | +2.2% |
| **The 3 weeks** | 11 | 4,097,733 | **0.78x** | **-2.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹388.00 | ₹508.45 | ₹316.20 | 23.7% | ₹366.60 | ₹374.93 | 5,282,107 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹409.95 | 2026-07-21 | ₹409.95 |
| cup low −21% ₹323.25 | 2026-10-09 | ₹323.25 |
| Pivot | 2026-11-11 | ₹404.60 |
| Last close | 2026-12-08 | ₹388.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 19.4% under the year's high ₹508.45 (2026-01-05) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 29.6% from ₹316.20 (2026-03-23) to ₹409.95 (2026-07-21) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.4%; the stock's usual weekly range 5.7%); ranges 12.4%, 6.3%, 4.1%, 5.2%, 5.6%, 4.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-18) traded 55.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 21.1% from the left peak ₹409.95 (2026-07-21) to the low ₹323.25 (2026-10-09) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 21.1% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 21.1% against the Nifty 500's 9.2% over the same weeks: 2.3x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 7 of the cup's 16 weekly closes (43.8%) in its lower third (≤ ₹352.15) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 4.6 months, 2026-07-21 to 2026-12-08 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 19 sessions (3.8 weeks) from 2026-11-11 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹369.65 on 2026-12-02, 2.9% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 66.8% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹369.65 against the base's midpoint ₹366.60 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹369.65 against the 10-week average ₹361.48 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 8.6% from the pivot ₹404.60 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹404.60 is 1.3% below the left peak ₹409.95 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 21.1% down from the top, 2.6 months from the start (2026-07-21) to the low (2026-10-09) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 19.4 weeks, 2026-07-21 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-09-11), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 100 (first third = 100); -4.0% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 27.5% over 40 weeks (2026-01-02 → 2026-10-09) and has improved for 9 weeks since; still 22.4% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +4.1%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +2.7% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-01-05 | Right side of the W forming for 229 sessions; pivot ₹404.60 is 4.3% above the last close ₹388.00 | no | vs market, base length, second bottom, middle, upper half, heavy selling, rs in base, rs recovery, rs outperform |
| Flat base | 2026-11-11 | Flat base forming for 19 sessions; pivot ₹404.60 is 4.3% above the last close ₹388.00 | no | clear uptrend, prior uptrend, flat length, consolidation, rs recovery, rs outperform |
| Cup with handle | 2026-05-25 | Breakout on 2026-06-24 over the pivot ₹410.50 on volume +5.5% vs normal; last close ₹388.00, -5.5% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, shakeout, breakout volume, rs recovery, rs outperform |
| Ascending base | 2026-03-27 | Breakout on 2026-06-24 over the pivot ₹412.55 on volume +5.5% vs normal; last close ₹388.00, -6.0% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market pullbacks, breakout volume, rs recovery, rs outperform |
| Base on top of base | 2025-10-29 | Breakout on 2025-12-31 over the pivot ₹494.45 on volume +216.6% vs normal; last close ₹388.00, -21.5% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | market new lows |
| Double bottom | 2025-11-12 | Breakout on 2025-12-19 over the pivot ₹469.30 on volume -19.3% vs normal; last close ₹388.00, -17.3% from the pivot | no | depth, vs market, base length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
