"""
chart.py — one company's weekly chart, in three panels:

  price    weekly bars (range, open tick, close tick), the 10- and 30-week
           moving averages, the pattern drawn on it (its base and handle /
           flag / second base shaded, its key points marked, the pivot line,
           the breakout)
  volume   weekly volume, NSE + BSE, with its 10-week average
  market   the general market: Nifty 50, Nifty Midcap 150 and Nifty Smallcap
           250, rebased to 100 at the chart's start, and the stock's relative
           strength against the Nifty 500 (dashed)

The weeks in which the Nifty 500 was in a correction (below its falling
30-week average) are shaded red in every panel.
"""

from __future__ import annotations

import datetime as dt

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt          # noqa: E402
import numpy as np                       # noqa: E402

from data import Bars                    # noqa: E402

UP, DOWN = "#1f7a3a", "#b3261e"
FILL = {"base": "#cfe3f7", "handle": "#fde2c4", "pole": "#e3d7f5", "flag": "#fde2c4"}
PIVOT, BREAK, CORR = "#d46a00", "#1565c0", "#f6d5d3"
INDEX_COLOURS = {"Nifty 50": "#1f4e8c", "Nifty Midcap 150": "#e08a1e", "Nifty Smallcap 250": "#7b4ea3"}
SHOW_WEEKS = 78


def _ma(x: np.ndarray, n: int) -> np.ndarray:
    out = np.full(len(x), np.nan)
    if len(x) >= n:
        c = np.cumsum(np.insert(x, 0, 0.0))
        out[n - 1:] = (c[n:] - c[:-n]) / n
    return out


def _value_on(series, day: str) -> float | None:
    """An index's close on the day, or on the last session before it."""
    i = int(np.searchsorted(np.array(series.dates), day, side="right")) - 1
    return float(series.close[i]) if i >= 0 else None


def first_week(b: Bars, main, show_weeks: int = SHOW_WEEKS) -> int:
    """The first week shown: the last `show_weeks`, or earlier when the pattern began before that."""
    k0 = max(0, len(b.w_c) - show_weeks)
    if main is not None:
        first = min([main.lip] + [s[0] for s in main.spans] + [m[0] for m in main.marks])
        k0 = max(0, min(k0, int(b.wk[first]) - 8))
    return k0


def shade_corrections(axes, wdates: list[str], mkt) -> None:
    """The market's corrections, shaded in every panel given."""
    if mkt is None or not hasattr(mkt, "phase"):
        return
    ph = [mkt.phase(d) for d in wdates]
    run = None
    for i, p in enumerate(ph + ["end"]):
        if p == "correction" and run is None:
            run = i
        elif p != "correction" and run is not None:
            for a in axes:
                a.axvspan(run - 0.5, i - 0.5, color=CORR, alpha=0.55, lw=0, zorder=0)
            run = None


def price_panels(ax, av, b: Bars, main, k0: int) -> None:
    """The price panel (the pattern underneath the weekly bars, the two averages) and the weekly-volume panel, for the
    weeks from k0."""
    nw = len(b.w_c)
    x = np.arange(k0, nw) - k0
    ma10, ma30 = _ma(b.w_c, 10)[k0:], _ma(b.w_c, 30)[k0:]
    vma10 = _ma(b.w_v, 10)[k0:]
    prev = np.concatenate([[b.w_o[k0]], b.w_c[k0:-1]])
    col = np.where(b.w_c[k0:] >= prev, UP, DOWN)
    # the pattern underneath the bars
    if main is not None:
        for s0, s1, kind in main.spans:
            ax.axvspan(int(b.wk[s0]) - k0 - 0.5, int(b.wk[s1]) - k0 + 0.5, color=FILL.get(kind, "#eeeeee"), alpha=0.75, lw=0, zorder=0.5)
        for day, price, label, where in main.marks:
            k = int(b.wk[day]) - k0
            ax.annotate(label, (k, price), xytext=(0, 14 if where == "above" else -24), textcoords="offset points", ha="center",
                        fontsize=7.5, arrowprops=dict(arrowstyle="-", color="#555"))
        if main.hs is not None and main.pivot:
            hs_k = int(b.wk[main.hs]) - k0
            ax.hlines(main.pivot, hs_k - 0.5, len(x) - 0.5, colors=PIVOT, linestyles="--", lw=1.2)
            ax.text(len(x) - 0.4, main.pivot, f" pivot ₹{main.pivot:,.2f}", color=PIVOT, va="center", fontsize=8)
        if main.breakout is not None:
            bo_k = int(b.wk[main.breakout]) - k0
            ax.annotate("breakout", (bo_k, b.c[main.breakout]), xytext=(18, -22), textcoords="offset points", fontsize=8,
                        color=BREAK, arrowprops=dict(arrowstyle="->", color=BREAK))
            av.bar(bo_k, b.w_v[bo_k + k0], width=0.7, color="none", edgecolor=BREAK, lw=1.6)
    # weekly bars
    ax.vlines(x, b.w_l[k0:], b.w_h[k0:], colors=col, lw=1.3)
    ax.hlines(b.w_o[k0:], x - 0.32, x, colors=col, lw=1.1)
    ax.hlines(b.w_c[k0:], x, x + 0.32, colors=col, lw=1.1)
    ax.plot(x, ma10, color="#3f51b5", lw=1.1, label="10-week average")
    ax.plot(x, ma30, color="#9e9e9e", lw=1.1, label="30-week average")
    ax.legend(loc="upper left", fontsize=8, frameon=False)
    ax.set_ylabel("₹ (adjusted for splits and bonuses)", fontsize=8)
    ax.grid(alpha=0.25)
    lo, hi = np.nanmin(b.w_l[k0:]), np.nanmax(b.w_h[k0:])
    ax.set_ylim(lo - 0.08 * (hi - lo), hi + 0.14 * (hi - lo))
    ax.set_xlim(-1, len(x) + 7)
    plt.setp(ax.get_xticklabels(), visible=False)
    # weekly volume
    av.bar(x, b.w_v[k0:], width=0.7, color=col, alpha=0.75)
    av.plot(x, vma10, color="#3f51b5", lw=1.0)
    av.set_ylabel("weekly volume\n(NSE + BSE)", fontsize=8)
    av.grid(alpha=0.25)
    av.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v / 1e6:.1f}M" if v >= 1e6 else f"{v / 1e3:.0f}K"))
    plt.setp(av.get_xticklabels(), visible=False)


def market_panel(am, b: Bars, k0: int, mkt) -> None:
    """The general market (Nifty 50, Midcap 150, Smallcap 250, rebased) and the stock's relative strength against the
    Nifty 500, for the weeks from k0."""
    if mkt is None or not getattr(mkt, "series", None):
        return
    x = np.arange(k0, len(b.w_c)) - k0
    wdates = b.w_dates[k0:]
    for name, colr in INDEX_COLOURS.items():
        s = mkt.series.get(name)
        if not s:
            continue
        v = np.array([_value_on(s, d) or np.nan for d in wdates])
        if np.isfinite(v[0]):
            am.plot(x, 100 * v / v[0], color=colr, lw=1.2, label=name if name == "Nifty 50" else name.replace("Nifty ", ""))
    n500 = mkt.series.get("Nifty 500")
    if n500:
        idx = np.array([_value_on(n500, d) or np.nan for d in wdates])
        rs = b.w_c[k0:] / idx
        if np.isfinite(rs[0]) and rs[0]:
            am.plot(x, 100 * rs / rs[0], color="#222", lw=1.1, ls="--", label="stock vs Nifty 500")
    am.axhline(100, color="#999", lw=0.6)
    am.legend(loc="upper left", fontsize=7.5, frameon=False, ncol=4)
    am.set_ylabel("market\n(start = 100)", fontsize=8)
    am.grid(alpha=0.25)


def time_axis(am, wdates: list[str]) -> None:
    """A tick at the first week of each calendar quarter, on the bottom panel."""
    ticks, labels, seen = [], [], set()
    for i, d in enumerate(wdates):
        d = dt.date.fromisoformat(d)
        key = (d.year, (d.month - 1) // 3)
        if key not in seen:
            seen.add(key)
            if ticks and i - ticks[-1] < 6:
                ticks.pop()
                labels.pop()
            ticks.append(i)
            labels.append(d.strftime("%b %Y"))
    am.set_xticks(ticks)
    am.set_xticklabels(labels, fontsize=8)


def draw(b: Bars, main, path, title: str, subtitle: str, mkt=None) -> None:
    k0 = first_week(b, main)
    wdates = b.w_dates[k0:]

    fig = plt.figure(figsize=(11, 8.4))
    ax = fig.add_axes([0.07, 0.42, 0.88, 0.47])
    av = fig.add_axes([0.07, 0.27, 0.88, 0.13], sharex=ax)
    am = fig.add_axes([0.07, 0.06, 0.88, 0.19], sharex=ax)

    shade_corrections((ax, av, am), wdates, mkt)
    price_panels(ax, av, b, main, k0)
    market_panel(am, b, k0, mkt)
    time_axis(am, wdates)
    for a in (ax, av, am):
        a.tick_params(labelsize=8)
    fig.text(0.07, 0.955, title, fontsize=12, weight="bold")
    fig.text(0.07, 0.925, subtitle, fontsize=9, color="#333")
    am.text(0.995, 0.96, "red shading: Nifty 500 in a correction", transform=am.transAxes, fontsize=7.5, color="#a33", ha="right", va="top")
    fig.savefig(path, dpi=88)
    plt.close(fig)
