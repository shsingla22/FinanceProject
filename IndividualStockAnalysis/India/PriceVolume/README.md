# PriceVolume

Daily price and volume of every NiftyTotalMarket company, from the exchanges'
own end-of-day files — and of any company added with `--add` (listed in
`NiftyTotalMarket/_added_members.csv`; at present the rest of the 1,250 largest
listed companies by market value, the "size list" of the constituents file).

| Source | What is taken |
|---|---|
| NSE bhavcopy (`nsearchives.nseindia.com/content/cm/`) | open, high, low, close, previous close, volume, traded value, trades |
| BSE bhavcopy (`www.bseindia.com/download/BhavCopy/Equity/`) | the company's BSE close, volume and traded value |
| NSE index closes (`nsearchives.nseindia.com/content/indices/`) | Nifty 50, Next 50, 100, 500, Total Market, Midcap 150, Midcap 100, Smallcap 250, Smallcap 100, Microcap 250 — open, high, low, close, volume, turnover |
| NSE daily bundle, corporate-action file (`…/archives/equities/bhavcopy/pr/`) | splits, bonuses, consolidations, demergers and their ex-dates |

The exchanges' common file layout begins on 8 July 2024, the first day this
store reads. Before that each exchange published its earlier layout (NSE's
`cm<DD><MON><YYYY>bhav.csv.zip`, BSE's `EQ_ISINCODE_<DDMMYY>.zip`); the
collector reads those too, back to 2016, for a store that starts earlier (a
backtest's). Weekends are asked for too, since the exchanges open for the
Budget and for Diwali.

## Files — `NiftyTotalMarket/`

| File | What |
|---|---|
| `<SYMBOL>.csv` | One row per trading day: `date, open, high, low, close, prev_close, volume_nse, value_nse, trades_nse, close_bse, volume_bse, value_bse, volume_total, series, adj_factor` |
| `_indices.csv` | `date, index, open, high, low, close, volume, turnover_cr` |
| `_corporate_actions.csv` | Every action applied or set aside: its factor, where it came from (NSE's stated ratio, the market's ratio for a demerger, or the price when NSE's file is silent), and whether the ex-date's price bears it out |
| `_corporate_actions_raw.csv` | What NSE's files listed |
| `_universe.csv` | symbol, ISIN, BSE scrip code, first and last day on file |
| `_days.csv` | Every day asked for and what each source answered (`pending` for a weekday whose files were not yet published — read again on the next run, never taken for a holiday) |
| `_listings.csv` | `symbol, isin, company, series, listed` — each company's NSE listing date, from NSE's equity list (`EQUITY_L.csv`), matched by symbol, then ISIN (`--listings`) |
| `_fetched_at.txt` | When the store was last refreshed |

Prices are stored **as they traded**. `adj_factor` is 1 except on an ex-date,
where it is what one old share's price becomes (0.1 for a 10-for-1 split,
0.5 for a 1:1 bonus). `fetch_price_volume.adjusted(rows)` multiplies every
earlier price by the later factors and divides earlier volumes by them.

A company is followed by its ISIN, then by its NSE symbol (a split changes
the ISIN), then by its earlier symbols from NSE's list of symbol changes. On
BSE it is followed by the ISIN NSE gives that day, then by its scrip code.

On a day with no NSE trade but a BSE trade, the row is BSE's own (open, high,
low, close, volume) and its `series` reads `BSE only` — a BSE-listed company
that NSE carried only at times, or a suspension on one exchange. Its
`volume_total` is then BSE's volume alone.

`_actions_reviewed.csv` (optional, in a store's folder): a corporate action
read by hand where NSE's file is silent or its date is wrong — `symbol,
ex_date, purpose, factor, note`. It is applied over what the files say, and
listed in `_corporate_actions.csv` as "reviewed by hand".

## Refresh

```bash
python3 fetch_price_volume.py                     # every day missing, up to today (only those)
python3 fetch_price_volume.py --until 2026-12-31
python3 fetch_price_volume.py --reread-actions    # NSE's corporate-action files again
python3 fetch_price_volume.py --reread-indices    # NSE's index files again
python3 fetch_price_volume.py --rebuild           # forget the store and read every day again
python3 fetch_price_volume.py --add CENTUM,XYZ    # keep companies outside the index list too
python3 fetch_price_volume.py --listings          # NSE's listing date of every company (_listings.csv)
```

A company added with `--add` stays in `_added_members.csv` and is refreshed with
the others from then on. When one has nothing on file, that run reads every day's
NSE and BSE files again to fill its history.

This is independent of every skill. Running it again reads only the days not
yet on file and rewrites the per-company files with their factors.

## A store of its own — `Backtest2022to2025/`

The ChartPattern backtest needs prices from 2020 for every company that was
among the largest at any time from April 2022 to March 2025 — including
those since renamed, merged or delisted. It has its own store, built from a
list of companies, with the per-company files gzipped:

```bash
python3 fetch_price_volume.py --store Backtest2022to2025 --compress --start 2020-01-01   # read (or refresh) it
python3 fetch_price_volume.py --store Backtest2022to2025 --compress --find-codes         # ISIN and BSE scrip code of each company
```

`Backtest2022to2025/_members.csv` lists the companies (today's symbol, the
symbols they were listed under, the months they were members), from the
point-in-time monthly list in
`VolumeAndPricingBacktest/ROLLING_MCAP1250_2019-06-01_to_2026-09-22/`.

The older `VolumeAndPricing/` folder holds Yahoo Finance data fetched for the
Darvas skill. This folder is the exchanges' own data, and the ChartPattern
skill's evaluation uses Yahoo only as a second source to check against.
