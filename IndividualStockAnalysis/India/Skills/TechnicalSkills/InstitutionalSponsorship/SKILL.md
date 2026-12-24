---
name: institutional-sponsorship
description: Judge a NiftyTotalMarket company by section 17 of the document, "Institutional Sponsorship". From NSE's quarterly shareholding patterns: twelve months of foreign and domestic institutional ownership as a quarterly trend, the latest quarter's change in shares held (material at 30%), new positions and stakes raised 30%+ among the named holders, and over-ownership against the universe. A reading model (Opus 5.5) says what kind each named shareholder and bulk/block-deal client is and which are the growth investors the document lists (Ashish Kacholia, Mukul Agrawal, Dolly Khanna, Vijay Kedia, 3P India, Ashish Dhawan, Stallion, Vanaja Sundar Iyer, Madhusudan Kela, Niveshaay, Carnelian …), held to the names on file. NSE's bulk and block deals show who bought on the big days; the document's assertion that large purchases in the daily data are mostly funds is checked on a random sample before it is used. Rights issues are listed. Use when asked who is buying a stock, whether institutions or named investors are adding, about promoter and FII/DII trends, or for the "I" of a growth-stock screen.
---

# InstitutionalSponsorship

*How each part works, the tests and the checks: [HOW_THE_SKILL_WORKS.md](HOW_THE_SKILL_WORKS.md).*

The document: **"It takes big demand to push the price of a stock up. So you will always need to look for stock purchases
of big growth investors."**

| Part | Weight | What is measured |
|---|---:|---|
| **Twelve months of institutional ownership** | 25% | foreign + domestic institutions' share over five quarter-ends: rising (up in 3+ of 4 quarters) 100, up 70, flat 40, down 0 |
| **The latest quarter's increase** | 25% | the change in shares held by institutions on the quarter before: +30% (material) scores 100, +10% 50, nil 20, a fall 0; foreign and domestic shown apart |
| **The growth investors** | 25% | the document's investors among the named holders and deal clients — **matched by the reading model** and by their names spelled out: a new position 100, raised 30%+ 90, held 50, cut 15; +10 for each further one buying |
| **Big buyers in the daily data** | 15% | funds' and growth investors' buying less selling in the year's bulk and block deals (the model says who is a fund, a trading firm …) |
| **New positions** | 10% | funds and investors new or raised 30%+ among the named holders in the latest quarter (index funds and ETFs left out) |
| Over-owned | −20 / −10 | institutions above 90% of companies (or half the shares): over-owned; above 80%: crowded |

## Run it

```
python3 ../../../ShareholdingPattern/fetch_shareholding_nse.py --only SONACOMS --quarters 6
python3 ../../../BulkBlockDeals/fetch_deals_nse.py --only SONACOMS
python3 scripts/scan.py --new-top 10
python3 scripts/assertion.py        # the document's assertion on large purchases, on a random sample
python3 scripts/evaluate.py
python3 -m pytest -q scripts/test_skill.py
```

## Output

`Analysis/NiftyTotalMarketAnalysis/InstitutionalSponsorshipAnalysis/`: `companies/{SYMBOL}.md`,
`INSTITUTIONAL_SPONSORSHIP_REPORT.md`, `ASSERTION_CHECK.md`, `INSTITUTIONAL_SPONSORSHIP_EVAL.md`, `_institutional.csv`,
`institutional_latest.json.gz`, `judgements/`.
