"""
The chart patterns this skill knows. Each module offers:

  NAME                          the pattern's name
  detect(bars, market, since)   every instance whose decisive part (a cup's
                                handle) forms on or after `since`, each
                                judged by the general rules and its own
  STAGES                        {stage: description}

To add a pattern (a double bottom, a flat base …): write its module beside
cup_with_handle.py, judge it with the shared rules in rules.py and its own
numbers in config.py, and list it here.
"""

from patterns import cup_with_handle

PATTERNS = {"cup_with_handle": cup_with_handle}
