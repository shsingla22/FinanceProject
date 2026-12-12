# HATSUN — HATSUN AGRO PRODUCT LTD.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 8 sessions; pivot ₹1,236.00 is 9.8% above the last close ₹1,125.60.** Does not qualify — fails vs market, shakeout, upper half, handle drop, rs recovery.

![weekly chart with the general market](../charts/HATSUN.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 311). Its size segment is the Nifty Smallcap 250. Over the last year: the stock +8.8%, Nifty 500 +1.6%, Nifty Smallcap 250 +9.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2014-06-20 (12.5 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 4.01x the average day of the 10 weeks before them — heavier — week by week 0.40x → 9.98x → 0.94x (mixed), while the price went +7.3%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (63,881 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 25,298 | 0.40x | +1.6% |
| 2026-12-04 | 5 | 637,691 | 9.98x | +7.0% |
| 2026-12-11 | 5 | 60,078 | 0.94x | -1.3% |
| **The 3 weeks** | 14 | 256,431 | **4.01x** | **+7.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,125.60 | ₹1,349.70 | ₹855.30 | 16.6% | ₹1,074.75 | ₹1,020.87 | 103,601 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,349.70 | 2026-09-15 | ₹1,349.70 |
| cup low −29% ₹958.40 | 2026-10-28 | ₹958.40 |
| Pivot | 2026-12-02 | ₹1,236.00 |
| Last close | 2026-12-11 | ₹1,125.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 57.8% from ₹855.30 (2026-01-30) to ₹1,349.70 (2026-09-15) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 15.4%, 7.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 19.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 29.0% from the left peak ₹1,349.70 (2026-09-15) to the low ₹958.40 (2026-10-28) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 29.0% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 29.0% against the Nifty 500's 6.6% over the same weeks: 4.4x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 6 of the cup's 12 weekly closes (50.0%) in its lower third (≤ ₹1,088.83) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.9 months, 2026-09-15 to 2026-12-11 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 8 sessions (1.6 weeks) from 2026-12-02 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,082.30 on 2026-12-03, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 145.7% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,082.30 against the base's midpoint ₹1,154.05 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,082.30 against the 10-week average ₹1,073.71 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone (§10: a cup with a wedging handle is a faulty pattern). | lows rising, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 12.4% from the pivot ₹1,236.00 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,236.00 is 8.4% below the left peak ₹1,349.70 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 29.0% down from the top, 1.4 months from the start (2026-09-15) to the low (2026-10-28) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 12.2 weeks, 2026-09-15 to 2026-12-11 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 88 then 89 (first third = 100); -6.8% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 20.3% over 9 weeks (2026-09-11 → 2026-11-13) and has improved for 4 weeks since; still 13.2% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock +25.0%, the Nifty 500 +9.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +2.2% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-12-02 | Handle forming for 5 sessions; pivot ₹1,207.80 is 7.3% above the last close ₹1,125.60 | no | vs market, rounded, base length, shakeout, upper half, consolidation, rs recovery |
| Flat base | 2026-10-07 | Flat base forming for 46 sessions; pivot ₹1,236.00 is 9.8% above the last close ₹1,125.60 | no | clear uptrend, flat depth, rs recovery |
| Base on top of base | 2026-08-28 | Breakout on 2026-09-11 over the pivot ₹1,222.00 on volume +60.9% vs normal; last close ₹1,125.60, -7.9% from the pivot | no | clear uptrend, prior uptrend, short advance, second length, market new lows, consolidation |
| Base on top of base | 2026-04-22 | Breakout on 2026-08-24 over the pivot ₹1,023.95 on volume +557.3% vs normal; last close ₹1,125.60, +9.9% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top, market new lows, rs recovery |
| Double bottom | 2026-04-23 | Breakout on 2026-08-14 over the pivot ₹978.00 on volume +137.6% vs normal; last close ₹1,125.60, +15.1% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, handle length, upper half, above 10wk, rs in base, rs recovery |
| Base on top of base | 2026-03-19 | Breakout on 2026-04-22 over the pivot ₹1,008.90 on volume +65.5% vs normal; last close ₹1,125.60, +11.6% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top, rs recovery |
| Flat base | 2026-01-19 | Breakout on 2026-03-19 over the pivot ₹988.80 on volume +10.9% vs normal; last close ₹1,125.60, +13.8% from the pivot | no | clear uptrend, prior uptrend, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
