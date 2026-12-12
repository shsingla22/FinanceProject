# DIACABS — Diamond Power Infrastructure Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 23 sessions; pivot ₹398.50 is 4.0% above the last close ₹383.00.** Does not qualify — fails vs market, rounded, base length, upper half, above 10wk, handle drop.

![weekly chart with the general market](../charts/DIACABS.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +161.2%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2023-09-15 (3.2 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 2.57x the average day of the 10 weeks before them — heavier — week by week 2.08x → 3.20x → 1.94x (mixed), while the price went +5.5%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,189,372 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 2,475,498 | 2.08x | -0.0% |
| 2026-12-04 | 5 | 3,808,890 | 3.20x | +5.2% |
| 2026-12-08 (in progress) | 2 | 2,309,130 | 1.94x | +0.3% |
| **The 3 weeks** | 11 | 3,051,337 | **2.57x** | **+5.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹383.00 | ₹404.00 | ₹115.57 | 5.2% | ₹364.32 | ₹310.89 | 1,623,289 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹390.00 | 2026-10-12 | ₹390.00 |
| cup low −22% ₹303.10 | 2026-10-26 | ₹303.10 |
| Pivot | 2026-11-05 | ₹398.50 |
| Last close | 2026-12-08 | ₹383.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 3.5% under the year's high ₹404.00 (2026-09-16); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 237.5% from ₹115.57 (2026-02-02) to ₹390.00 (2026-10-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 5.7%; the stock's usual weekly range 9.4%); ranges 15.8%, 6.6%, 9.4%, 7.2%, 11.5%, 8.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 65.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30, 2026-11-08, 2026-12-04); 1 such down week(s) (2026-11-27) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 22.3% from the left peak ₹390.00 (2026-10-12) to the low ₹303.10 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 22.3% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.3% against the Nifty 500's 3.8% over the same weeks: 5.9x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 1 of the cup's 3 weekly closes (33.3%) in its lower third (≤ ₹332.07) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.9 months, 2026-10-12 to 2026-12-08 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 23 sessions (4.6 weeks) from 2026-11-05 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹338.15 on 2026-12-01, 7.6% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 70.8% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹338.15 against the base's midpoint ₹346.55 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹338.15 against the 10-week average ₹356.84 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 15.1% from the pivot ₹398.50 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹398.50 is -2.2% ABOVE the left peak ₹390.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 22.3% down from the top, 0.5 months from the start (2026-10-12) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 8.0 weeks, 2026-10-12 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 2 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 100 (first third = 100); -3.1% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 15.6% over 2 weeks (2026-10-09 → 2026-10-23) and has improved for 7 weeks since; still 9.5% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +93.2%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +0.3% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-05 | Flat base forming for 23 sessions; pivot ₹398.50 is 4.0% above the last close ₹383.00 | no | flat length, flat depth, consolidation |
| High tight flag | 2026-08-12 | Breakout on 2026-09-15 over the pivot ₹379.00 on volume -68.3% vs normal; last close ₹383.00, +1.1% from the pivot (the same base also meets the flat base rules) | no | pole gain, pole weeks, breakout volume |
| Base on top of base | 2026-04-20 | Breakout on 2026-05-06 over the pivot ₹171.90 on volume +200.2% vs normal; last close ₹383.00, +122.8% from the pivot | no | clear uptrend, second length, market new lows, consolidation |
| Flat base | 2026-02-26 | Breakout on 2026-04-16 over the pivot ₹146.00 on volume +121.2% vs normal; last close ₹383.00, +162.3% from the pivot | no | clear uptrend, flat depth, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
