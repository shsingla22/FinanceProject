# LMW — LMW LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 78 sessions; pivot ₹20,151.00 is 9.2% above the last close ₹18,454.00.** Does not qualify — fails clear uptrend, on top, rs recovery.

![weekly chart with the general market](../charts/LMW.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 389). Its size segment is the Nifty Smallcap 250. Over the last year: the stock +22.9%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-03-29 (31.7 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.32x the average day of the 10 weeks before them — heavier — week by week 1.20x → 1.60x → 0.84x (mixed), while the price went +5.5%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (5,941 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 7,145 | 1.20x | -3.0% |
| 2026-12-04 | 5 | 9,492 | 1.60x | +6.7% |
| 2026-12-08 (in progress) | 2 | 5,008 | 0.84x | +1.9% |
| **The 3 weeks** | 11 | 7,823 | **1.32x** | **+5.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹18,454.00 | ₹20,151.00 | ₹11,920.00 | 8.4% | ₹16,969.60 | ₹16,862.63 | 6,547 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-08-13 | ₹18,747.00 |
| top +13% | 2026-08-17 | ₹20,151.00 |
| 2nd base low | 2026-10-23 | ₹15,317.00 |
| Pivot | 2026-08-17 | ₹20,151.00 |
| Last close | 2026-12-08 | ₹18,454.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-06-19): the left peak is 0.6% under the year's high ₹17,063.00 (2025-07-15); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-06-19): up 42.3% from ₹11,920.00 (2026-03-30) to ₹16,957.00 (2026-06-19) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.4%; the stock's usual weekly range 5.6%); ranges 10.8%, 5.5%, 4.6%, 5.9%, 7.8%, 4.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-01) traded 38.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-14, 2026-08-21, 2026-12-04); 1 such down week(s) (2026-10-23) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-08-13 over ₹17,800.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +13.2% over that pivot, to ₹20,151.00 on 2026-08-17 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹15,317.00 is 13.9% under the first base's pivot ₹17,800.00 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 78 sessions (15.6 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 24.0% down from the top, 2.2 months from the start (2026-08-17) to the low (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 15.6 weeks, 2026-08-17 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-10-23); 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-01), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 93 then 93 (first third = 100); -9.9% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 16.0% over 14 weeks (2026-08-21 → 2026-11-27) and has improved for 2 weeks since; still 9.9% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +18.4%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +4.7% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-12 | Breakout on 2026-12-04 over the pivot ₹18,025.00 on volume +4.1% vs normal; last close ₹18,454.00, +2.4% from the pivot | no | clear uptrend, flat length, breakout volume, consolidation, rs recovery |
| Flat base | 2026-06-19 | Breakout on 2026-08-13 over the pivot ₹17,800.00 on volume +636.1% vs normal; last close ₹18,454.00, +3.7% from the pivot | no | clear uptrend, heavy selling |
| Ascending base | 2026-02-10 | Breakout on 2026-08-13 over the pivot ₹17,699.00 on volume +636.1% vs normal; last close ₹18,454.00, +4.3% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks, heavy selling |
| Base on top of base | 2026-05-27 | Breakout on 2026-06-17 over the pivot ₹16,198.00 on volume +303.4% vs normal; last close ₹18,454.00, +13.9% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, consolidation |
| Cup with handle | 2026-02-10 | Breakout on 2026-05-26 over the pivot ₹15,246.00 on volume +22.9% vs normal; last close ₹18,454.00, +21.0% from the pivot | no | clear uptrend, prior uptrend, rounded, breakout volume, rs recovery |
| Double bottom | 2025-11-06 | Breakout on 2026-02-04 over the pivot ₹15,500.00 on volume +63.5% vs normal; last close ₹18,454.00, +19.1% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
