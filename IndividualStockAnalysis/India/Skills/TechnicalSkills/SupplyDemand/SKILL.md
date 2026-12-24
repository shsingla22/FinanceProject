---
name: supply-demand
description: Judge a NiftyTotalMarket company by section 15 of the document, "Supply and demand — big volume demand at key points". Sets each session's volume against the 3-month average, weighs volume on up days against down days, checks that volume dried up in the latest pullback and jumped 40–50% above normal on the ChartPattern skill's breakout; measures the supply of stock (shares outstanding against the universe, the floating supply), management's own stake and its trend, splits and bonus issues (oversized, or after a long run) and buybacks (10% or more at a growth company). A reading model (Opus 5.5) judges from the shareholding pattern, the management changes and the latest call whether the company is run by entrepreneurs with a stake or by caretakers, and reads its buyback filings; every quote it gives is checked against its source. Use when asked about volume at key points, accumulation or distribution, float, promoter holding, entrepreneurial management, stock splits, buybacks, or for the "S" of a growth-stock screen.
---

# SupplyDemand

*How each part works, the tests and the checks: [HOW_THE_SKILL_WORKS.md](HOW_THE_SKILL_WORKS.md).*

The document: **"Price of everything is determined by demand and supply … Best way is to watch daily volumes."**

| Part | Weight | What is measured | From |
|---|---:|---|---|
| **Daily volume at key points** | 40% | each session's volume against the average of the 63 before; up-day against down-day volume over 50 sessions; volume in the latest pullback (should dry up); volume on the ChartPattern breakout (should be 40–50% above normal) | the price store |
| **Management's own stake** | 20% | the promoter group's stake plus the directors' and key managers', and the promoters' change over four quarters | NSE shareholding patterns |
| **Entrepreneurial management** | 20% | founder-led, promoter family runs it, a professional with a stake, promoter-owned but run by a hired chief, a caretaker, a foreign parent's subsidiary, a public-sector company — **judged by the reading model**, with quotes checked against its sources | shareholding pattern, ManagementChange skill, NewSkill reading, the latest call |
| **Small supply of stock** | 20% | shares outstanding ranked among all companies with a shareholding pattern (fewer is better); the float and its value shown | NSE shareholding patterns |
| Buyback | up to +10 | a buyback of 10% or more of the shares at a growth company — **read from the filings by the model** | exchange filings |
| Splits | −10 each | a split or bonus that multiplies the shares 4× or more; one after the price had doubled in the year before | corporate actions |

Grades: A+ 85+, A 75+, B+ 65+, B 55+, C 40+, D 25+, E below.

## Run it

```
python3 ../../../ShareholdingPattern/fetch_shareholding_nse.py --only SONACOMS --quarters 6   # the data, if not on file
python3 scripts/scan.py --new-top 10          # the NewSkill's ten best rated
python3 scripts/scan.py --only SONACOMS,ETERNAL
python3 scripts/evaluate.py
python3 -m pytest -q scripts/test_skill.py
```

The model is Opus 5.5 (`SKILL_LLM_MODEL` to change it); each answer is kept in `judgements/` and asked again only when
its question changes. `--no-model` judges management from the shareholding alone.

## Output

`Analysis/NiftyTotalMarketAnalysis/SupplyDemandAnalysis/`: `companies/{SYMBOL}.md`, `SUPPLY_DEMAND_REPORT.md`,
`SUPPLY_DEMAND_EVAL.md`, `_supply_demand.csv`, `supply_demand_latest.json.gz`, `judgements/`.
