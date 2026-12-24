# The document's assertion on large purchases, checked

> "In the daily volume and price information try to find more than 1000 to 10,000 or more stock purchases, they are mostly big growth investors or funds. Try to verify this assertion before implementing."

A fixed random sample of 120 companies of the universe (seed 17), over the year to 15 Dec 2026. The daily data gives each day's volume and number of trades, so the size of the average trade. A **large-lot day** is one whose average trade was 3× the median of the 63 sessions before, on 1.5× the usual volume. NSE's bulk deals (one client, 0.5% of the shares or more in a day) and block deals (single trades of ₹10 crore or more) name who bought and sold; the reading model (claude-opus-5-5) said what kind each client is (59 of 59 names read).

|  | Days |
| --- | ---: |
| Large-lot days | 198 |
| … with a bulk or block deal that day | 44 |
| … a fund or a growth investor among the clients | 13 |
| … a fund or a growth investor buying | 10 |
| … only trading firms | 24 |

Clients on the large-lot days with a deal, by kind (days with at least one of each): trading_firm 30, fund 13, company 6, person 4, other 3, growth_investor 1.

**The assertion does not hold on this sample:** on only 30% of the large-lot days with a named deal was a fund or a growth investor a client. Large trades in the daily data are not taken as institutional buying; the skill shows them, and scores only the buying the deals name.

Most large-lot days had no bulk or block deal (154 of 198): what moved on them cannot be named from the exchange's data, which is why the rule is not scored on the daily data alone.

A fixed count of 1,000–10,000 shares is not used: 1,000 shares is ₹10 lakh at ₹1,000 a share and ₹1 lakh at ₹100, so a large trade is measured against the stock's own usual trade.

## Examples

| Company | Day | Average trade | Usual | Deals |
| --- | --- | ---: | ---: | --- |
| ABCAPITAL | 27 Feb 2026 | 477 | 87 | BNP PARIBAS FINANCIAL MARKETS (fund, buy 976); BNP PARIBAS FINANCIAL MARKETS (fund, sell 30,609,786) |
| AFCONS | 1 Dec 2026 | 133 | 42 | ALPHAGREP SECURITIES PRIVATE LIMITED (trading_firm, buy 2,511,266); ALPHAGREP SECURITIES PRIVATE LIMITED (trading_firm, sell 2,511,266); MICROCURVES TRADING PRIVATE LIMITED (trading_firm, buy 2,408,149); MICROCURVES TRADING PRIVATE LIMITED (trading_firm, sell 2,408,149); QE SECURITIES LLP (trading_firm, buy 2,446,999); QE SECURITIES LLP (trading_firm, sell 2,422,245) |
| AWFIS | 9 Oct 2026 | 154 | 38 | KRITAGYATA TRUST (other, buy 1,150,000); PEAK XV PARTNERS INVESTMENTS V (fund, sell 1,215,493) |
| BAJAJELEC | 20 Jan 2026 | 78 | 15 | NK SECURITIES RESEARCH PRIVATE LIMITED (trading_firm, buy 769,215); NK SECURITIES RESEARCH PRIVATE LIMITED (trading_firm, sell 769,215) |
| BALAMINES | 8 Jan 2026 | 38 | 10 | CLT RESEARCH TECH PRIVATE LTD (trading_firm, buy 189,324); CLT RESEARCH TECH PRIVATE LTD (trading_firm, sell 189,324); ELIXIR WEALTH MANAGEMENT PRIVATE LIMITED (trading_firm, buy 222,568); ELIXIR WEALTH MANAGEMENT PRIVATE LIMITED (trading_firm, sell 222,568); IRAGE BROKING SERVICES LLP (trading_firm, buy 263,057); IRAGE BROKING SERVICES LLP (trading_firm, sell 208,653); JUNOMONETA FINSOL PRIVATE LIMITED (trading_firm, buy 242,655); JUNOMONETA FINSOL PRIVATE LIMITED (trading_firm, sell 242,464); MICROCURVES TRADING PRIVATE LIMITED (trading_firm, buy 529,310); MICROCURVES TRADING PRIVATE LIMITED (trading_firm, sell 529,310); MUSIGMA SECURITIES (trading_firm, buy 300,000); MUSIGMA SECURITIES (trading_firm, sell 300,000); NK SECURITIES RESEARCH PRIVATE LIMITED (trading_firm, buy 588,576); NK SECURITIES RESEARCH PRIVATE LIMITED (trading_firm, sell 588,576); PACE STOCK BROKING SERVICES PVT LTD (trading_firm, buy 182,854); PACE STOCK BROKING SERVICES PVT LTD (trading_firm, sell 182,854); QE SECURITIES LLP (trading_firm, buy 203,074); QE SECURITIES LLP (trading_firm, sell 204,478) |
| BALAMINES | 13 Jan 2026 | 38 | 10 | ALPHAGREP SECURITIES PRIVATE LIMITED (trading_firm, buy 191,416); ALPHAGREP SECURITIES PRIVATE LIMITED (trading_firm, sell 191,416); HRTI PRIVATE LIMITED (trading_firm, buy 332,803); HRTI PRIVATE LIMITED (trading_firm, sell 329,546); JUNOMONETA FINSOL PRIVATE LIMITED (trading_firm, buy 275,134); JUNOMONETA FINSOL PRIVATE LIMITED (trading_firm, sell 275,279); QE SECURITIES LLP (trading_firm, buy 206,054); QE SECURITIES LLP (trading_firm, sell 210,510) |
| BALAMINES | 14 Jan 2026 | 35 | 10 | HRTI PRIVATE LIMITED (trading_firm, buy 262,509); HRTI PRIVATE LIMITED (trading_firm, sell 265,315); JUNOMONETA FINSOL PRIVATE LIMITED (trading_firm, buy 214,983); JUNOMONETA FINSOL PRIVATE LIMITED (trading_firm, sell 215,674) |
| BALUFORGE | 14 Dec 2026 | 103 | 33 | ARTHKUMBH VENTURES LLP (other, buy 640,696); ARTHKUMBH VENTURES LLP (other, sell 1,375,150); MORGAN STANLEY ASIA SINGAPORE PTE (fund, buy 1,200,000) |
| BLACKBUCK | 22 Apr 2026 | 93 | 21 | QUANT MUTUAL FUND (fund, buy 1,080,000) |
| DBL | 24 Jul 2026 | 71 | 21 | MICROCURVES TRADING PRIVATE LIMITED (trading_firm, buy 1,230,087); MICROCURVES TRADING PRIVATE LIMITED (trading_firm, sell 1,230,087) |
| DIAMONDYD | 6 Mar 2026 | 78 | 18 | IRAGE BROKING SERVICES LLP (trading_firm, buy 2,146); IRAGE BROKING SERVICES LLP (trading_firm, sell 238,135); SETU SECURITIES PRIVATE LIMITED (trading_firm, buy 249,000) |
| DIAMONDYD | 27 Mar 2026 | 70 | 18 | AUTHUM INVESTMENT & INFRASTRUCTURE LIMITED (company, buy 160,000); F3 ADVISORS PRIVATE LIMITED (trading_firm, buy 132,000) |
| DIAMONDYD | 5 Aug 2026 | 101 | 14 | AUTHUM INVESTMENT & INFRASTRUCTURE LIMITED (company, buy 217,598) |
| DIAMONDYD | 7 Aug 2026 | 45 | 14 | AUTHUM INVESTMENT & INFRASTRUCTURE LIMITED (company, buy 273,968) |
| DOLPHIN | 24 Feb 2026 | 100 | 19 | IRAGE BROKING SERVICES LLP (trading_firm, buy 352,108); IRAGE BROKING SERVICES LLP (trading_firm, sell 339,650); NK SECURITIES RESEARCH PRIVATE LIMITED (trading_firm, buy 1,076,836); NK SECURITIES RESEARCH PRIVATE LIMITED (trading_firm, sell 1,076,836); PACE STOCK BROKING SERVICES PVT LTD (trading_firm, buy 220,791); PACE STOCK BROKING SERVICES PVT LTD (trading_firm, sell 220,791); PRRSAAR COMMODITIES PVT LTD (trading_firm, buy 275,023); PRRSAAR COMMODITIES PVT LTD (trading_firm, sell 275,023); QICAP MARKETS LLP (trading_firm, buy 483,897); QICAP MARKETS LLP (trading_firm, sell 483,897); SILVERLEAF CAPITAL SERVICES PRIVATE LIMITED (trading_firm, buy 537,032); SILVERLEAF CAPITAL SERVICES PRIVATE LIMITED (trading_firm, sell 537,032) |
| DOLPHIN | 12 Aug 2026 | 101 | 15 | JAYANTIBHAI VIRJIBHAI BABARIYA (person, buy 450,000) |
| ELECTCAST | 28 Sep 2026 | 828 | 125 | ASHA KEJRIWAL (person, buy 5,594,400); BELGRAVE INVESTMENT FUND (fund, sell 18,762,000); MAYANK KEJRIWAL (person, buy 8,342,600); WILCOX MERCHANTS PRIVATE LIMITED (company, buy 4,825,000); ASHA KEJRIWAL (person, buy 5,594,400); BELGRAVE INVESTMENT FUND (fund, sell 18,762,000); BELGRAVE INVESTMENT FUND (fund, sell 10,148,695); MAYANK KEJRIWAL (person, buy 8,342,600); WILCOX MERCHANTS PRIVATE LIMITED (company, buy 4,825,000) |
| FINPIPE | 17 Jun 2026 | 177 | 43 | HDFC LIFE INSURANCE CO. LTD. (fund, sell 4,270,000) |
| GENUSPOWER | 30 Jun 2026 | 157 | 43 | BUOYANT OPPORTUNITIES STRATEGY (fund, buy 2,241,379); BUOYANT OPPORTUNITIES STRATEGY-III (fund, buy 2,241,379); CHISWICK INVESTMENT PTE LTD (fund, sell 10,344,827); MADHURI MADHUSUDAN KELA (growth_investor, buy 1,379,310); PROFITEX SHARES & SECURITIES PRIVATE LIMITED (trading_firm, buy 4,482,759); BUOYANT OPPORTUNITIES STRATEGY (fund, buy 2,241,379); BUOYANT OPPORTUNITIES STRATEGY-III (fund, buy 2,241,379); CHISWICK INVESTMENT PTE LTD (fund, sell 10,344,827); D3 STOCK VISION LLP (trading_firm, buy 530,658); D3 STOCK VISION LLP (trading_firm, sell 2,050,659); IRAGE BROKING SERVICES LLP (trading_firm, buy 707,127); IRAGE BROKING SERVICES LLP (trading_firm, sell 3,895,374); MANSI SHARE AND STOCK BROKING PRIVATE LIMITED (trading_firm, buy 342,032); MANSI SHARE AND STOCK BROKING PRIVATE LIMITED (trading_firm, sell 1,776,028); MARWADI CHANDARANA INTERMEDIARIES BROKERS PRIVATE LIMITED (trading_firm, buy 1,909,034); MARWADI CHANDARANA INTERMEDIARIES BROKERS PRIVATE LIMITED (trading_firm, sell 2,144,034); PROFITEX SHARES & SECURITIES PRIVATE LIMITED (trading_firm, buy 4,482,759) |
| HAPPSTMNDS | 10 Mar 2026 | 74 | 21 | JUNOMONETA FINSOL PRIVATE LIMITED (trading_firm, buy 900,697); JUNOMONETA FINSOL PRIVATE LIMITED (trading_firm, sell 900,832); MUSIGMA SECURITIES (trading_firm, buy 1,013,348); MUSIGMA SECURITIES (trading_firm, sell 1,013,348) |
