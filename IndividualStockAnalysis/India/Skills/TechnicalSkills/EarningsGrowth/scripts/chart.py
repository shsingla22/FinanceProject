"""One chart per company: quarterly EPS, quarterly sales and annual EPS, one measure per panel (no second axis).
A bar is blue when it is up 25%+ on the same period a year earlier (the document's minimum), grey otherwise, red for a
loss; the year-on-year change is written over the latest quarters, the window the rules judge."""
from __future__ import annotations

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt                     # noqa: E402
from matplotlib.patches import Patch                # noqa: E402

import config as K                                  # noqa: E402
from data import Company, year_before               # noqa: E402
from rules import GROWTH, TURNAROUND, growth        # noqa: E402

UP, FLAT, LOSS, NONE = "#257de0", "#9c9c9c", "#ec4647", "#dedede"
INK, INK2, GRID = "#191919", "#666666", "#e6e6e6"
LABELLED = 4


def _colour(v, g, k):
    if v is not None and v < 0:
        return LOSS
    if k == "no figure":
        return NONE
    return UP if (k == GROWTH and g is not None and g >= K.EPS_MIN_GROWTH) or k == TURNAROUND else FLAT


def _panel(ax, periods, values, title, unit, labelled):
    xs = list(range(len(periods)))
    vals = [values.get(p) for p in periods]
    gk = [growth(values.get(p), values.get(year_before(p))) for p in periods]
    cols = [_colour(v, g, k) for v, (g, k) in zip(vals, gk)]
    ax.bar(xs, [v or 0 for v in vals], color=cols, width=0.62, edgecolor="white", linewidth=2, zorder=2)
    ax.axhline(0, color=INK2, linewidth=0.8, zorder=3)
    top = max([abs(v) for v in vals if v is not None] or [1])
    for i, (v, (g, k)) in enumerate(zip(vals, gk)):
        if i < len(periods) - labelled or v is None:
            continue
        txt = f"{g * 100:+.0f}%" if g is not None else ("loss→profit" if k == TURNAROUND else "")
        if txt:
            ax.text(i, (v if v > 0 else 0) + top * 0.04, txt, ha="center", va="bottom", fontsize=8, color=INK)
    ax.set_xticks(xs)
    ax.set_xticklabels([p.replace(" 20", " '") for p in periods], fontsize=7.5, color=INK2)
    ax.set_title(title, loc="left", fontsize=10, color=INK)
    ax.set_ylabel(unit, fontsize=8, color=INK2)
    ax.tick_params(axis="y", labelsize=7.5, colors=INK2)
    ax.grid(axis="y", color=GRID, linewidth=0.8, zorder=0)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(GRID)
    ax.set_ylim(min(0, min([v for v in vals if v is not None] or [0]) * 1.15), top * 1.22)


def draw(c: Company, path, subtitle: str = "") -> None:
    qs = c.quarters
    sales = {p: c.q.get("Sales", p) for p in c.q.periods}
    years = [p for p in c.a.periods if c.eps_a.get(p) is not None][-7:]
    fig, axs = plt.subplots(3, 1, figsize=(9.6, 8.4), gridspec_kw={"height_ratios": [1.15, 1, 0.9], "hspace": 0.55})
    fig.patch.set_facecolor("white")
    fig.suptitle(f"{c.symbol} — {c.company}", x=0.06, y=0.985, ha="left", fontsize=12.5, color=INK, fontweight="bold")
    if subtitle:
        fig.text(0.06, 0.945, subtitle, ha="left", fontsize=9, color=INK2)
    _panel(axs[0], qs, c.eps_q, "Quarterly EPS (₹) — change on the same quarter a year earlier", "₹ per share", LABELLED)
    _panel(axs[1], qs, sales, ("Quarterly revenue" if c.lender else "Quarterly sales") + " (₹ crore)", "₹ crore", LABELLED)
    _panel(axs[2], years, c.eps_a, "Annual EPS (₹)", "₹ per share", 3)
    fig.legend(handles=[Patch(color=UP, label="up 25%+ on a year earlier"), Patch(color=FLAT, label="up less, or down"),
                        Patch(color=LOSS, label="a loss"),
                        Patch(color=NONE, label="no year-earlier figure on file")], loc="lower left", bbox_to_anchor=(0.06, 0.005), ncol=4,
               frameon=False, fontsize=8.5, labelcolor=INK)
    fig.savefig(path, dpi=110, bbox_inches="tight")
    plt.close(fig)
