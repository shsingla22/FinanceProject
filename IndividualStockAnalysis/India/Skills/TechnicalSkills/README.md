# TechnicalSkills

Skills that read the price and volume of a stock rather than its accounts.

| Skill | What it does |
|---|---|
| [ChartPattern](ChartPattern/SKILL.md) | Finds the seven chart patterns of *Common chart patterns* — cup with handle, saucer with handle, double bottom, flat base, high tight flag, base on top of base, ascending base — in the NiftyTotalMarket companies, and judges each by its own rules, the document's general rules and the general market. |

They read the exchanges' own daily price and volume files, kept in
`IndividualStockAnalysis/India/PriceVolume/` and refreshed by
`PriceVolume/fetch_price_volume.py`.
