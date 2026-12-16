# NAUKRI — Info Edge (India) Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 87 sessions; pivot ₹1,391.00 is 7.0% above the last close ₹1,300.00.** Does not qualify — fails clear uptrend, flat depth, sideways, rs in base, rs recovery.

![weekly chart with the general market](../charts/NAUKRI.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -5.5%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2006-11-21 (20.1 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.90x the average day of the 10 weeks before them — about the same — week by week 0.94x → 1.01x → 0.51x (mixed), while the price went +8.0%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,511,547 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 1,426,546 | 0.94x | +0.3% |
| 2026-12-11 | 5 | 1,533,282 | 1.01x | +5.6% |
| 2026-12-15 (in progress) | 2 | 764,720 | 0.51x | +2.0% |
| **The 3 weeks** | 12 | 1,360,715 | **0.90x** | **+8.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,300.00 | ₹1,391.00 | ₹908.30 | 6.5% | ₹1,219.09 | ₹1,189.85 | 1,424,824 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹1,391.00 | 2026-08-11 | ₹1,391.00 |
| low −18% | 2026-10-28 | ₹1,138.40 |
| Pivot | 2026-08-11 | ₹1,391.00 |
| Last close | 2026-12-15 | ₹1,300.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 3.3% under the year's high ₹1,437.80 (2025-08-21); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 53.1% from ₹908.30 (2026-05-25) to ₹1,391.00 (2026-08-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.4%; the stock's usual weekly range 5.7%); ranges 3.3%, 5.0%, 5.0%, 5.0%, 8.2%, 3.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 54.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 87 sessions (17.4 weeks) from 2026-08-11 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 18.2% from the base's high ₹1,391.00 to its low ₹1,138.40 (2026-10-28) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 18.2% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -12.3% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 18.2% down from the top, 2.6 months from the start (2026-08-11) to the low (2026-10-28) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 17.4 weeks, 2026-08-11 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-10-01, 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 91 (first third = 100); -5.6% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 15.0% over 12 weeks (2026-08-28 → 2026-11-20) and has improved for 4 weeks since; still 6.7% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +32.3%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +5.3% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-10-16 | Breakout on 2026-12-09 over the pivot ₹1,241.60 on volume +186.2% vs normal; last close ₹1,300.00, +4.7% from the pivot | no | clear uptrend, depth, vs market, rounded, base length, upper half, above 10wk, rs recovery |
| Double bottom | 2026-08-11 | Breakout on 2026-12-09 over the pivot ₹1,269.20 on volume +186.2% vs normal; last close ₹1,300.00, +2.4% from the pivot | no | clear uptrend, second bottom, handle length, upper half, above 10wk, rs in base, rs recovery |
| Base on top of base | 2026-07-08 | Breakout on 2026-07-28 over the pivot ₹1,229.10 on volume +33.1% vs normal; last close ₹1,300.00, +5.8% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, breakout volume, consolidation, rs recovery, rs outperform |
| Flat base | 2026-04-21 | Breakout on 2026-07-07 over the pivot ₹1,080.90 on volume +625.7% vs normal; last close ₹1,300.00, +20.3% from the pivot | no | clear uptrend, prior uptrend, flat depth, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
