"""
figure.py — one company's chart: the price, its patterns and its earnings on ONE weekly time axis, the same
SHOW_WEEKS weeks in every panel.

  results      each quarter's results, at the week the price could first trade on them: the quarter and its EPS
               growth on a year earlier (a dotted line runs down from each through the panels below)
  price        the ChartPattern skill's own price panel: weekly bars, the 10- and 30-week averages, the leading
               pattern drawn on it (base, handle, pivot, breakout)
  patterns     every pattern of the year the ChartPattern skill judged: its base as a line, its breakout as a triangle
  volume       weekly volume (NSE + BSE) with its 10-week average
  growth       EPS growth and sales growth on a year earlier, as the market knew them: each steps to the new figure
               the week the results came out
  EPS          the quarter's EPS, a bar at the week it was announced
  market       Nifty 50, Midcap 150, Smallcap 250 and the stock's relative strength (the ChartPattern skill's panel)

The weeks the Nifty 500 was in a correction are shaded in every panel. One measure per panel; the price and volume
panels and the market panel are drawn by the ChartPattern skill's own chart code.
"""
from __future__ import annotations

import io

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt                     # noqa: E402
import numpy as np                                  # noqa: E402
from matplotlib.lines import Line2D                 # noqa: E402
from PIL import Image                               # noqa: E402

import settings as T                                # noqa: E402
from results import ESTIMATED, Result               # noqa: E402
from skills import CP, EG                           # noqa: E402

INK, INK2, GRID = "#191919", "#666666", "#e6e6e6"
EPS_C, SALES_C = "#257de0", "#f47230"               # the two growth lines (checked as a pair: evals/palette.txt)
STRONG, PLAIN, LOSS, NONE = "#257de0", "#9c9c9c", "#ec4647", "#dedede"
QUAL, OTHER = "#1565c0", "#9e9e9e"                  # a pattern that qualifies / one that does not
CODES = {"cup_with_handle": "cup", "saucer_with_handle": "saucer", "double_bottom": "W", "flat_base": "flat",
         "high_tight_flag": "flag", "base_on_base": "base/base", "ascending_base": "ascending"}
LANES = 4
CAP_MIN, CAP_MAX, FLOOR = 1.0, 3.0, -1.0           # the growth panel's range: at least to +100%, at most +300%, never under −100%


def _colour(r: Result) -> str:
    if r.eps is not None and r.eps < 0:
        return LOSS
    if r.strong is None:
        return NONE
    return STRONG if r.strong else PLAIN


def _x(b, r: Result, k0: int) -> float | None:
    """The week of a result on the chart's axis; None when it falls outside the window."""
    if r.session is None or r.session < 0:
        return None
    k = int(b.wk[r.session]) - k0
    return float(k) if k >= 0 else None


def _lanes(spans: list[dict], pad: int = 9) -> list[tuple[dict, int]]:
    """Each pattern's lane in the strip, so that no two overlap (the leading pattern first, then those that qualify,
    then the latest); patterns beyond the last lane are left out."""
    order = sorted(spans, key=lambda s: (not s["main"], not s["qualifies"], -s["x1"]))
    lanes: list[list[tuple[float, float]]] = [[] for _ in range(LANES)]
    out = []
    for s in order:
        a, z = s["x0"] - pad, s["x1"] + 2
        for i, used in enumerate(lanes):
            if all(z < u0 or a > u1 for u0, u1 in used):
                used.append((a, z))
                out.append((s, i))
                break
    return out


def _growth_panel(ag, xs: list[float], rs: list[Result], right: float) -> None:
    R = EG.R
    vals = [v for r in rs for v, k in ((r.eps_growth, r.eps_kind), (r.sales_growth, r.sales_kind)) if k == R.GROWTH and v is not None]
    cap = min(max(CAP_MIN, max(vals, default=0) * 1.12), CAP_MAX)
    floor = max(min(min(vals, default=0) * 1.2, -0.25), FLOOR)
    # a loss has no growth rate: it is marked on a row of its own under the scale, clear of the lines
    lossy = any(r.eps_kind == R.LOSS for r in rs)
    under = floor - 0.16 * (cap - floor) if lossy else floor
    for name, colr, pick in (("EPS", EPS_C, lambda r: (r.eps_growth, r.eps_kind)), ("sales", SALES_C, lambda r: (r.sales_growth, r.sales_kind))):
        px, py = [], []
        for i, (x, r) in enumerate(zip(xs, rs)):
            g, k = pick(r)
            nxt = xs[i + 1] if i + 1 < len(xs) else right
            if k == R.GROWTH and g is not None:
                y = min(max(g, floor), cap)
                px += [x, nxt]
                py += [y, y]
                ag.plot([x], [y], marker="o", ms=4.5, color=colr, mec="white", mew=0.8, zorder=4)
                if g > cap or g < floor:
                    ag.annotate(f"{g * 100:+.0f}%", (x, y), xytext=(3, -9 if g > cap else 6), textcoords="offset points", fontsize=6.8, color=INK)
            else:
                px += [x, nxt]
                py += [np.nan, np.nan]
                if name == "EPS" and k in (R.TURNAROUND, R.LOSS):
                    y = cap if k == R.TURNAROUND else under
                    ag.plot([x], [y], marker="D", ms=4.5, color=STRONG if k == R.TURNAROUND else LOSS, mec="white", mew=0.8, zorder=4, clip_on=False)
                    ag.annotate("loss→profit" if k == R.TURNAROUND else "a loss", (x, y), xytext=(5, -9 if k == R.TURNAROUND else -2.5),
                                textcoords="offset points", fontsize=6.8, color=INK)
        ag.plot(px, py, color=colr, lw=2, solid_joinstyle="miter", zorder=3, label=f"{name} growth")
    ag.axhline(0, color=INK2, lw=0.8, zorder=2)
    ag.axhline(EG.K.EPS_MIN_GROWTH, color=INK2, lw=0.8, ls=(0, (4, 3)), zorder=2)
    ag.annotate("25%: the EPS minimum", (right, EG.K.EPS_MIN_GROWTH), xytext=(-3, 2.5), textcoords="offset points", fontsize=6.8,
                color=INK2, ha="right", va="bottom")
    ag.set_ylim(under - 0.08 * (cap - floor), cap + 0.1 * (cap - floor))
    ag.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v * 100:+.0f}%"))
    ag.set_ylabel("growth on a\nyear earlier", fontsize=8)
    ag.legend(loc="upper left", fontsize=7.5, frameon=False, ncol=2)
    ag.grid(axis="y", color=GRID, lw=0.8)


def _eps_panel(ae, xs: list[float], rs: list[Result]) -> None:
    vals = [r.eps for r in rs if r.eps is not None]
    top, low = max([abs(v) for v in vals] or [1.0]), min(vals + [0.0])
    for x, r in zip(xs, rs):
        if r.eps is None:
            continue
        est = r.how == ESTIMATED
        ae.bar(x, r.eps, width=5.2, color="white" if est else _colour(r), edgecolor=_colour(r) if est else "white", linewidth=1.4 if est else 1.5, zorder=3)
        ae.text(x, max(r.eps, 0) + top * 0.05, f"₹{r.eps:,.2f}" if abs(r.eps) < 1000 else f"₹{r.eps:,.0f}", ha="center", va="bottom", fontsize=6.6, color=INK)
    ae.axhline(0, color=INK2, lw=0.8, zorder=2)
    ae.set_ylim(low * 1.25 if low < 0 else 0, top * 1.32)
    ae.set_ylabel("quarterly EPS\n(₹ per share)", fontsize=8)
    ae.grid(axis="y", color=GRID, lw=0.8)


def draw(b, main, spans: list[dict], tl: list[Result], path, title: str, lines: list[str], mkt=None) -> None:
    """`main` is the ChartPattern Pattern drawn on the price panel (or None); `spans` are the year's judged patterns
    as {key, lip, end, breakout, qualifies, main} in bar numbers; `tl` the results timeline."""
    C = CP.C
    k0 = C.first_week(b, main, T.SHOW_WEEKS)
    wdates = b.w_dates[k0:]
    nx = len(wdates)
    right = nx - 0.5

    fig = plt.figure(figsize=(11.5, 13.2))
    left, width = 0.075, 0.865
    ar = fig.add_axes([left, 0.895, width, 0.030])
    ax = fig.add_axes([left, 0.575, width, 0.318], sharex=ar)
    ap = fig.add_axes([left, 0.527, width, 0.044], sharex=ar)
    av = fig.add_axes([left, 0.440, width, 0.080], sharex=ar)
    ag = fig.add_axes([left, 0.290, width, 0.130], sharex=ar)
    ae = fig.add_axes([left, 0.172, width, 0.100], sharex=ar)
    am = fig.add_axes([left, 0.050, width, 0.104], sharex=ar)
    below = (ax, ap, av, ag, ae)

    C.shade_corrections((ax, ap, av, ag, ae, am), wdates, mkt)
    C.price_panels(ax, av, b, main, k0)
    C.market_panel(am, b, k0, mkt)

    # ---- the results, at the week the price could first trade on them
    shown = [(x, r) for r in tl if (x := _x(b, r, k0)) is not None]
    for x, r in shown:
        est = r.how == ESTIMATED
        for a in below:
            a.axvline(x, color=INK2, lw=0.7, ls=(0, (1, 2.5)), zorder=1)
        ar.plot([x], [0.16], marker="s", ms=6, color="white" if est else _colour(r), mec=_colour(r), mew=1.3, clip_on=False, zorder=4)
        g = EG.R.describe(r.eps_growth, r.eps_kind)
        g = {EG.R.TURNAROUND: "loss→profit", EG.R.LOSS: "a loss", EG.R.MISSING: "—"}.get(g, "EPS " + g.replace(".0%", "%"))
        if r.eps_kind == EG.R.GROWTH and r.eps_growth is not None:
            g = f"EPS {r.eps_growth * 100:+.0f}%"
        ar.text(x, 0.36, f"{r.quarter[:3]} ’{r.quarter[-2:]}{' (est.)' if est else ''}\n{g}", ha="center", va="bottom", fontsize=6.9, color=INK, linespacing=1.15)
    ar.set_ylim(0, 1)
    ar.axis("off")
    ar.text(-0.9, 0.62, "results:", ha="right", va="center", fontsize=7.5, color=INK2)

    # ---- every pattern of the year: its base and its breakout
    placed = []
    for s in spans:
        x0, x1 = int(b.wk[s["lip"]]) - k0, int(b.wk[s["end"]]) - k0
        if x1 < 0:
            continue
        placed.append({**s, "x0": max(x0, -0.5), "x1": x1, "xb": None if s["breakout"] is None else int(b.wk[s["breakout"]]) - k0})
    laid = _lanes(placed)
    for s, lane in laid:
        y = LANES - 1 - lane
        colr = QUAL if s["qualifies"] else OTHER
        ap.hlines(y, s["x0"], s["x1"], colors=colr, lw=3.6 if s["main"] else 2.0, zorder=3)
        if s["xb"] is not None:
            ap.plot([s["xb"]], [y], marker="^", ms=6.5 if s["main"] else 5.5, color=colr, mec="white", mew=0.6, zorder=4)
        ap.text(s["x0"] - 0.6, y, CODES.get(s["key"], s["key"]), ha="right", va="center", fontsize=6.6, color=INK,
                weight="bold" if s["main"] else "normal")
    ap.set_ylim(-0.7, LANES - 0.3)
    ap.set_yticks([])
    ap.set_ylabel("patterns", fontsize=8)
    if len(placed) > len(laid):
        ap.text(right + 0.4, 0, f" +{len(placed) - len(laid)} more", fontsize=6.8, color=INK2, va="center")
    if not placed:
        ap.text(nx / 2, (LANES - 1) / 2, "no pattern in the year", ha="center", va="center", fontsize=7.5, color=INK2)

    # ---- the earnings on the same weeks
    xs, rs = [x for x, _ in shown], [r for _, r in shown]
    # the figure known before the window opens holds from its left edge
    before = [r for r in tl if r.session is not None and _x(b, r, k0) is None and (r.session < 0 or int(b.wk[r.session]) - k0 < 0)]
    gx, gr = ([-0.5] + xs, [before[-1]] + rs) if before else (xs, rs)
    _growth_panel(ag, gx, gr, right)
    _eps_panel(ae, xs, rs)

    for a in (ar, ax, ap, av, ag, ae):
        plt.setp(a.get_xticklabels(), visible=False)
    for a in (ap, ag, ae):
        for side in ("top", "right"):
            a.spines[side].set_visible(False)
    C.time_axis(am, wdates)
    for a in (ax, ap, av, ag, ae, am):
        a.tick_params(labelsize=8)
    ax.set_xlim(-1, nx + 7)
    lo, hi = np.nanmin(b.w_l[k0:]), np.nanmax(b.w_h[k0:])
    ax.set_ylim(lo - 0.06 * (hi - lo), hi + 0.10 * (hi - lo))

    fig.text(left, 0.978, title, fontsize=12.5, weight="bold", color=INK)
    for i, s in enumerate(lines[:2]):
        fig.text(left, 0.960 - 0.016 * i, s, fontsize=8.8, color="#333")
    am.text(0.995, 0.96, "red shading: Nifty 500 in a correction", transform=am.transAxes, fontsize=7.5, color="#a33", ha="right", va="top")
    fig.legend(handles=[
        Line2D([], [], marker="s", ls="", ms=6.5, color=STRONG, label="results: EPS up 25%+ on sales up 20%+"),
        Line2D([], [], marker="s", ls="", ms=6.5, color=PLAIN, label="less than that"),
        Line2D([], [], marker="s", ls="", ms=6.5, color=LOSS, label="a loss"),
        Line2D([], [], marker="s", ls="", ms=6.5, color="white", mec=INK2, label="date estimated"),
        Line2D([], [], color=QUAL, lw=3, marker="^", ms=6, label="pattern: base and breakout (qualifies)"),
        Line2D([], [], color=OTHER, lw=2, marker="^", ms=5.5, label="(fails a core rule)"),
    ], loc="lower left", bbox_to_anchor=(left - 0.005, 0.004), ncol=6, frameon=False, fontsize=7.6, labelcolor=INK, handletextpad=0.4, columnspacing=1.3)
    buf = io.BytesIO()
    fig.savefig(buf, dpi=88)
    plt.close(fig)
    # the chart's flat colours fit a 256-colour palette: a third of the file's size, the same picture
    Image.open(buf).convert("RGB").quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(path, optimize=True)
