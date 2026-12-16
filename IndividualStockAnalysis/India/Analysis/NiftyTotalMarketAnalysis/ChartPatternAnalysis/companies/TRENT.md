# TRENT — Trent Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 10 sessions; pivot ₹3,465.00 is 8.1% above the last close ₹3,204.20.** Does not qualify — fails clear uptrend, second length, market new lows, consolidation, rs in base, rs recovery.

![weekly chart with the general market](../charts/TRENT.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +17.6%, Nifty 500 +2.9%, Nifty 100 +1.6%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2004-06-07 (22.5 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.84x the average day of the 10 weeks before them — about the same — week by week 1.21x → 0.55x → 0.66x (mixed), while the price went -2.1%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,116,747 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 1,352,989 | 1.21x | +2.5% |
| 2026-12-11 | 5 | 613,547 | 0.55x | -3.9% |
| 2026-12-15 (in progress) | 2 | 734,332 | 0.66x | -0.6% |
| **The 3 weeks** | 12 | 941,779 | **0.84x** | **-2.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,204.20 | ₹3,465.00 | ₹2,183.67 | 7.5% | ₹3,123.88 | ₹2,981.08 | 1,111,046 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-10-30 | ₹3,017.30 |
| top +15% | 2026-12-02 | ₹3,465.00 |
| 2nd base low | 2026-12-15 | ₹3,121.30 |
| Pivot | 2026-12-02 | ₹3,465.00 |
| Last close | 2026-12-15 | ₹3,204.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-06): the left peak is 14.2% under the year's high ₹3,782.67 (2025-09-04) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-06): up 48.6% from ₹2,183.67 (2026-03-30) to ₹3,244.50 (2026-08-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 3.4%; the stock's usual weekly range 5.7%); ranges 5.3%, 5.2%, 4.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 39.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-10-30 over ₹3,004.70 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +15.3% over that pivot, to ₹3,465.00 on 2026-12-02 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹3,121.30 is 3.9% above the first base's pivot ₹3,004.70 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 10 sessions (2.0 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 9.9% down from the top, 0.4 months from the start (2026-12-02) to the low (2026-12-15) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.0 weeks, 2026-12-02 to 2026-12-15 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-12-11), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 95 (first third = 100); -5.0% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 17.7% over 13 weeks (2026-07-03 → 2026-10-01) and has improved for 11 weeks since; still 7.6% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +10.4%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +1.7% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-02 | Breakout on 2026-12-02 over the pivot ₹3,399.70 on volume +130.3% vs normal; last close ₹3,204.20, -5.8% from the pivot | no | clear uptrend, on top |
| Double bottom | 2026-07-03 | Breakout on 2026-11-20 over the pivot ₹3,244.50 on volume +37.3% vs normal; last close ₹3,204.20, -1.2% from the pivot | no | clear uptrend, vs market, breakout volume, rs recovery |
| Cup with handle | 2026-08-06 | Breakout on 2026-10-30 over the pivot ₹3,004.70 on volume +408.6% vs normal; last close ₹3,204.20, +6.6% from the pivot | no | clear uptrend, vs market, rounded, upper half, above 10wk, rs recovery |
| Double bottom | 2026-04-22 | Breakout on 2026-06-17 over the pivot ₹2,903.33 on volume +238.2% vs normal; last close ₹3,204.20, +10.4% from the pivot | no | clear uptrend, depth, vs market, base length, rs recovery |
| Flat base | 2026-04-22 | Breakout on 2026-06-17 over the pivot ₹2,998.67 on volume +238.2% vs normal; last close ₹3,204.20, +6.9% from the pivot | no | clear uptrend, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
