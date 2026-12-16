# DIACABS — Diamond Power Infrastructure Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-12-10 over the pivot ₹401.90 on volume +99.3% vs normal; last close ₹414.55, +3.1% from the pivot.** Does not qualify — fails flat length, flat depth, consolidation.

**§11:** +3.1% from the pivot, its RS line at a 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/DIACABS.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +192.5%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2023-09-15 (3.2 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 2.31x the average day of the 10 weeks before them — heavier — week by week 2.95x → 2.14x → 1.14x (falling), while the price went +14.2%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,293,341 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 3,808,890 | 2.95x | +5.2% |
| 2026-12-11 | 5 | 2,761,573 | 2.14x | +9.2% |
| 2026-12-15 (in progress) | 2 | 1,476,106 | 1.14x | -0.6% |
| **The 3 weeks** | 12 | 2,983,711 | **2.31x** | **+14.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹414.55 | ₹424.90 | ₹115.57 | 2.4% | ₹371.10 | ₹319.40 | 1,792,984 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −16% | 2026-12-01 | ₹338.15 |
| base high ₹401.90 | 2026-12-09 | ₹401.90 |
| Pivot | 2026-12-09 | ₹401.90 |
| Breakout | 2026-12-10 | ₹404.80 |
| Last close | 2026-12-15 | ₹414.55 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 1.4% under the year's high ₹404.00 (2026-09-16); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 244.8% from ₹115.57 (2026-02-02) to ₹398.50 (2026-11-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 5.9%; the stock's usual weekly range 9.8%); ranges 15.8%, 6.6%, 9.4%, 7.2%, 11.5%, 12.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-20) traded 70.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04, 2026-12-11); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 24 sessions (4.8 weeks) from 2026-11-05 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 15.9% from the base's high ₹401.90 to its low ₹338.15 (2026-12-01) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 15.9% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -1.6% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +99.3% against the 50-day average on 2026-12-10 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹404.80, +0.7% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 15.1% down from the top, 0.9 months from the start (2026-11-05) to the low (2026-12-01) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.8 weeks, 2026-11-05 to 2026-12-09 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-11-08, 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 101 (first third = 100); +2.7% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 15.6% over 2 weeks (2026-10-09 → 2026-10-23) and has improved for 7 weeks since; still 6.8% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-09: the stock +95.0%, the Nifty 500 +8.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +3.3% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| High tight flag | 2026-08-12 | Breakout on 2026-09-15 over the pivot ₹379.00 on volume -68.3% vs normal; last close ₹414.55, +9.4% from the pivot (the same base also meets the flat base rules) | no | pole gain, pole weeks, breakout volume |
| Base on top of base | 2026-04-20 | Breakout on 2026-05-06 over the pivot ₹171.90 on volume +200.2% vs normal; last close ₹414.55, +141.2% from the pivot | no | clear uptrend, second length, market new lows, consolidation |
| Flat base | 2026-02-26 | Breakout on 2026-04-16 over the pivot ₹146.00 on volume +121.2% vs normal; last close ₹414.55, +183.9% from the pivot | no | clear uptrend, flat depth, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
