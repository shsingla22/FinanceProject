"""
The chart patterns of *Common chart patterns*, each a module of its own:

  cup_with_handle     the cup with handle
  saucer_with_handle  the saucer with handle
  double_bottom       the double bottom (a W)
  flat_base           the flat base
  high_tight_flag     the high tight flag
  base_on_base        the base on top of a base
  ascending_base      the ascending base

Each offers NAME, KEY, STAGES, METHOD (how each of its rules is read) and
detect(bars, market, since, context): every instance whose base ends on or
after `since` (or that is still live on the last day), judged by the shared
general rules (rules.py) and its own. They run in this order; `context` is
what the earlier ones found, for the patterns the document defines by an
earlier base (a flat base "usually" follows a cup, saucer or double bottom;
a base on top of a base sits on one; an ascending base follows a run-up off
one).

To add a pattern: write its module beside these, and list it here.
"""

from patterns import (ascending_base, base_on_base, cup_with_handle, double_bottom, flat_base,  # noqa: F401
                      high_tight_flag, saucer_with_handle)

PATTERNS = {
    "cup_with_handle": cup_with_handle,
    "saucer_with_handle": saucer_with_handle,
    "double_bottom": double_bottom,
    "flat_base": flat_base,
    "high_tight_flag": high_tight_flag,
    "base_on_base": base_on_base,
    "ascending_base": ascending_base,
}
