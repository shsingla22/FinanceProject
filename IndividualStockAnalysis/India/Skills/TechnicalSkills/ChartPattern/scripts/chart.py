"""
chart.py — one company's weekly chart: price bars with the 10- and 30-week
moving averages, the pattern marked on it (left peak, cup, handle, pivot,
breakout), and weekly volume with its 10-week average beneath.
"""

from __future__ import annotations

import datetime as dt

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt          # noqa: E402
import numpy as np                       # noqa: E402

from data import Bars                    # noqa: E402

UP, DOWN = "#1f7a3a", "#b3261e"
CUP, HANDLE, PIVOT, BREAK = "#cfe3f7", "#fde2c4", "#d46a00", "#1565c0"
SHOW_WEEKS = 78


def _ma(x: np.ndarray, n: int) -> np.ndarray:
    out = np.full(len(x), np.nan)
    if len(x) >= n:
        c = np.cumsum(np.insert(x, 0, 0.0))
        out[n - 1:] = (c[n:] - c[:-n]) / n
    return out


def draw(b: Bars, main, path, title: str, subtitle: str) -> None:
    nw = len(b.w_c)
    k0 = max(0, nw - SHOW_WEEKS)
    if main is not None:
        k0 = max(0, min(k0, int(b.wk[main.lip]) - 8))
    ks = np.arange(k0, nw)
    x = ks - k0
    ma10, ma30 = _ma(b.w_c, 10)[k0:], _ma(b.w_c, 30)[k0:]
    vma10 = _ma(b.w_v, 10)[k0:]
    prev = np.concatenate([[b.w_o[k0]], b.w_c[k0:-1]])
    up = b.w_c[k0:] >= prev
    col = np.where(up, UP, DOWN)

    fig = plt.figure(figsize=(11, 6.4))
    ax = fig.add_axes([0.07, 0.34, 0.9, 0.54])
    av = fig.add_axes([0.07, 0.08, 0.9, 0.22], sharex=ax)
    # the pattern underneath the bars
    if main is not None:
        lip_k, end_k = int(b.wk[main.lip]) - k0, int(b.wk[main.end]) - k0
        cup_end = int(b.wk[main.rec if main.rec is not None else main.end]) - k0
        ax.axvspan(lip_k - 0.5, cup_end + 0.5, color=CUP, alpha=0.6, lw=0)
        if main.hs is not None:
            hs_k = int(b.wk[main.hs]) - k0
            ax.axvspan(hs_k - 0.5, end_k + 0.5, color=HANDLE, alpha=0.8, lw=0)
            ax.hlines(main.pivot, hs_k - 0.5, len(x) - 0.5, colors=PIVOT, linestyles="--", lw=1.2)
            ax.text(len(x) - 0.4, main.pivot, f" pivot ₹{main.pivot:,.2f}", color=PIVOT, va="center", fontsize=8)
        ax.annotate(f"left peak\n₹{main.peak:,.2f}", (lip_k, main.peak), xytext=(0, 14), textcoords="offset points",
                    ha="center", fontsize=8, arrowprops=dict(arrowstyle="-", color="#555"))
        low_k = int(b.wk[main.low]) - k0
        ax.annotate(f"cup low −{main.depth * 100:.0f}%\n₹{main.cup_low:,.2f}", (low_k, main.cup_low), xytext=(0, -26),
                    textcoords="offset points", ha="center", fontsize=8, arrowprops=dict(arrowstyle="-", color="#555"))
        if main.breakout is not None:
            bo_k = int(b.wk[main.breakout]) - k0
            ax.annotate("breakout", (bo_k, b.c[main.breakout]), xytext=(18, -22), textcoords="offset points", fontsize=8,
                        color=BREAK, arrowprops=dict(arrowstyle="->", color=BREAK))
            av.bar(bo_k, b.w_v[bo_k + k0], width=0.7, color="none", edgecolor=BREAK, lw=1.6)
    # weekly bars: the range, the open to the left, the close to the right
    ax.vlines(x, b.w_l[k0:], b.w_h[k0:], colors=col, lw=1.3)
    ax.hlines(b.w_o[k0:], x - 0.32, x, colors=col, lw=1.1)
    ax.hlines(b.w_c[k0:], x, x + 0.32, colors=col, lw=1.1)
    ax.plot(x, ma10, color="#3f51b5", lw=1.1, label="10-week average")
    ax.plot(x, ma30, color="#9e9e9e", lw=1.1, label="30-week average")
    ax.legend(loc="upper left", fontsize=8, frameon=False)
    ax.set_ylabel("₹ (adjusted for splits and bonuses)", fontsize=8)
    ax.grid(alpha=0.25)
    lo, hi = np.nanmin(b.w_l[k0:]), np.nanmax(b.w_h[k0:])
    ax.set_ylim(lo - 0.06 * (hi - lo), hi + 0.12 * (hi - lo))
    ax.set_xlim(-1, len(x) + 7)
    plt.setp(ax.get_xticklabels(), visible=False)
    # weekly volume
    av.bar(x, b.w_v[k0:], width=0.7, color=col, alpha=0.75)
    av.plot(x, vma10, color="#3f51b5", lw=1.0)
    av.set_ylabel("weekly volume\n(NSE + BSE)", fontsize=8)
    av.grid(alpha=0.25)
    av.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v / 1e6:.1f}M" if v >= 1e6 else f"{v / 1e3:.0f}K"))
    # a tick at each quarter
    ticks, labels, seen = [], [], set()
    for i, k in enumerate(ks):
        d = dt.date.fromisoformat(b.w_dates[k])
        key = (d.year, (d.month - 1) // 3)
        if key not in seen:
            seen.add(key)
            if ticks and i - ticks[-1] < 6:                # two labels in the same few weeks overlap: keep the later
                ticks.pop()
                labels.pop()
            ticks.append(i)
            labels.append(d.strftime("%b %Y"))
    av.set_xticks(ticks)
    av.set_xticklabels(labels, fontsize=8)
    for a in (ax, av):
        a.tick_params(labelsize=8)
    fig.text(0.07, 0.95, title, fontsize=12, weight="bold")
    fig.text(0.07, 0.915, subtitle, fontsize=9, color="#333")
    fig.savefig(path, dpi=88)
    plt.close(fig)
