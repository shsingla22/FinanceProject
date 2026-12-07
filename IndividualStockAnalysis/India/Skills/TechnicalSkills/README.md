# TechnicalSkills

Skills that read the price and volume of a stock rather than its accounts.

| Skill | What it does |
|---|---|
| [ChartPattern](ChartPattern/SKILL.md) | Finds chart patterns in the NiftyTotalMarket companies and judges each by the rules of *Common chart patterns*. The cup with handle comes first; more patterns can be added beside it. |

They read the exchanges' own daily price and volume files, kept in
`IndividualStockAnalysis/India/PriceVolume/` and refreshed by
`PriceVolume/fetch_price_volume.py`.
