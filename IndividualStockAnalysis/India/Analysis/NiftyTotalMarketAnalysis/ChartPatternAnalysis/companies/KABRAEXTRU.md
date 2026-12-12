# KABRAEXTRU — KABRA EXTRUSION TECHNIK L

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**High tight flag: Flag forming for 49 sessions; pivot ₹888.70 is 9.3% above the last close ₹813.30.** Does not qualify — fails pole weeks, flag depth, rs recovery.

![weekly chart with the general market](../charts/KABRAEXTRU.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,020). It ranks 1,020 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +244.9%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-09-06 (31.3 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.37x the average day of the 10 weeks before them — lighter — week by week 0.30x → 0.45x → 0.29x (mixed), while the price went +12.9%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (143,047 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 42,290 | 0.30x | -1.1% |
| 2026-12-04 | 5 | 64,247 | 0.45x | +14.2% |
| 2026-12-08 (in progress) | 2 | 42,036 | 0.29x | -0.0% |
| **The 3 weeks** | 11 | 52,224 | **0.37x** | **+12.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹813.30 | ₹888.70 | ₹180.00 | 8.5% | ₹749.80 | ₹543.26 | 90,722 |

## The pattern: High tight flag

| Point | Date | Price |
|---|---|---:|
| pole start ₹345.65 | 2026-07-24 | ₹345.65 |
| flag top +157% | 2026-09-28 | ₹888.70 |
| flag low −27% | 2026-10-26 | ₹645.20 |
| Pivot | 2026-09-28 | ₹888.70 |
| Last close | 2026-12-08 | ₹813.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 393.7% from ₹180.00 (2026-01-20) to ₹888.70 (2026-09-28) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 6.7%; the stock's usual weekly range 11.2%); ranges 17.0%, 10.2%, 8.3%, 8.1%, 15.0%, 4.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 36.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 5 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-31, 2026-08-07, 2026-08-14, 2026-09-11); 0 such down week(s) | ✅ pass |
| Pole · core | The stock moves 100%–120% in a very short period: the pole. | up 157.1% from ₹345.65 (2026-07-24) to ₹888.70 (2026-09-28) | ✅ pass |
| Pole · core | … in 4–8 weeks. | 45 sessions (9.0 weeks) | ❌ **fail** |
| Flag · core | It then corrects sideways no more than 10%–25%: the flag. | 27.4% from the top ₹888.70 to the flag's low ₹645.20 (2026-10-26) | ❌ **fail** |
| Flag | … usually in 3, 4, 5 weeks. | 9.8 weeks | ❌ **fail** |
| Flag · core | Volume subsides at the flag. | the flag's average daily volume is 15.5% of the pole's | ✅ pass |
| Flag | Tight closes at the flag. | the flag's 11 weekly closes lie within 19.8% of one another | ❌ **fail** |
| Market | It occurs in few stocks during a bull market. | the Nifty 500 was in correction when the pole topped (2026-09-28) | ❌ **fail** |
| Pivot and breakout · core | Volume suddenly rises at the buy point (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 27.4% down from the top, 0.9 months from the start (2026-09-28) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 89 then 93 (first third = 100); -4.4% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 20.7% over 7 weeks (2026-09-25 → 2026-11-13) and has improved for 4 weeks since; still 10.6% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +242.2%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +5.5% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2025-08-28 | Breakout on 2026-07-06 over the pivot ₹284.50 on volume +1087.1% vs normal; last close ₹813.30, +185.9% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, rs recovery |
| Flat base | 2026-04-22 | Breakout on 2026-06-30 over the pivot ₹267.00 on volume +309.4% vs normal; last close ₹813.30, +204.6% from the pivot | no | clear uptrend, flat depth, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
