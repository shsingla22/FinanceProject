# KISSHT — ONEMI TECHNOLOGY SOL LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 24 sessions; pivot ₹381.60 is 18.6% above the last close ₹321.85.** Does not qualify — fails vs market, rounded, base length, upper half, above 10wk, handle drop, rs in base, rs recovery.

![weekly chart with the general market](../charts/KISSHT.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 772). It ranks 772 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +54.3%, Nifty 500 +4.7%, Nifty Microcap 250 +4.0%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2026-05-08 (0.6 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.49x the average day of the 10 weeks before them — lighter — week by week 0.54x → 0.50x → 0.34x (falling), while the price went -3.4%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,359,697 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 738,966 | 0.54x | -3.2% |
| 2026-12-11 | 5 | 681,576 | 0.50x | +1.6% |
| 2026-12-15 (in progress) | 2 | 468,378 | 0.34x | -1.7% |
| **The 3 weeks** | 12 | 669,955 | **0.49x** | **-3.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹321.85 | ₹388.15 | ₹190.00 | 17.1% | ₹330.95 | ₹320.12 | 1,075,813 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹388.15 | 2026-10-05 | ₹388.15 |
| cup low −23% ₹298.40 | 2026-11-02 | ₹298.40 |
| Pivot | 2026-11-11 | ₹381.60 |
| Last close | 2026-12-15 | ₹321.85 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 104.3% from ₹190.00 (2026-05-08) to ₹388.15 (2026-10-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 6.9%; the stock's usual weekly range 11.5%); ranges 10.8%, 9.7%, 8.5%, 9.2%, 4.7%, 4.0% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 85.0% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 23.1% from the left peak ₹388.15 (2026-10-05) to the low ₹298.40 (2026-11-02) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 23.1% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 23.1% against the Nifty 500's 3.8% over the same weeks: 6.1x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 5 weekly closes (40.0%) in its lower third (≤ ₹328.32) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.3 months, 2026-10-05 to 2026-12-15 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 24 sessions (4.8 weeks) from 2026-11-11 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹314.00 on 2026-12-09, 10.6% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 30.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹314.00 against the base's midpoint ₹343.27 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹314.00 against the 10-week average ₹335.08 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 17.7% from the pivot ₹381.60 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹381.60 is 1.7% below the left peak ₹388.15 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 23.1% down from the top, 0.9 months from the start (2026-10-05) to the low (2026-11-02) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 10.0 weeks, 2026-10-05 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 88 (first third = 100); -21.2% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 21.7% over 11 weeks (2026-10-01 → 2026-12-15) and has improved for 0 weeks since; still 21.7% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +18.8%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -11.8% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-11 | Flat base forming for 24 sessions; pivot ₹381.60 is 18.6% above the last close ₹321.85 | no | flat length, flat depth, consolidation, rs in base, rs recovery |
| Base on top of base | 2026-09-17 | Second base forming for 61 sessions; pivot ₹388.15 is 20.6% above the last close ₹321.85 | no | rs in base, rs recovery |
| Flat base | 2026-07-27 | Breakout on 2026-09-17 over the pivot ₹351.50 on volume +63.8% vs normal; last close ₹321.85, -8.4% from the pivot | no | flat depth |
| Double bottom | 2026-07-27 | Breakout on 2026-09-07 over the pivot ₹320.05 on volume +0.9% vs normal; last close ₹321.85, +0.6% from the pivot | no | vs market, base length, breakout volume, consolidation |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
