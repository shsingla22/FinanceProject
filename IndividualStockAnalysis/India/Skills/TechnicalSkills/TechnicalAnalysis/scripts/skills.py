"""
skills.py — the ChartPattern and the EarningsGrowth skills, loaded side by side and used as they are.

Each of the two skills is a folder of scripts that import one another by plain name (`config`, `data`, `rules`,
`scan`, `chart` …), and both use the same names. To have both in one process, each skill's modules are kept in its
own `Skill` object; entering it (`with CP:`) puts ITS modules under those names, leaving it puts back what was there.
Every call into a skill's code is made inside its `with` block, so an import one of its functions makes while it
runs (`import chart`, `from patterns import PATTERNS`) finds its own module.

    from skills import CP, EG
    with CP:
        bars = CP.D.load("TDPOWERSYS", "2026-12-08")
    with EG:
        company = EG.D.load("TDPOWERSYS")

Nothing of the two skills is copied or changed here: the patterns found and the earnings rules judged are theirs.
(This skill's own modules — settings, results, connect, figure, analyse, verify — are named so that they clash with
neither.)
"""
from __future__ import annotations

import importlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TECH = HERE.parents[1]                      # …/Skills/TechnicalSkills
INDIA = HERE.parents[3]                     # …/IndividualStockAnalysis/India


def _stems(folder: Path) -> set[str]:
    return ({p.stem for p in folder.glob("*.py") if not p.stem.startswith("test_")}
            | {p.name for p in folder.iterdir() if p.is_dir() and (p / "__init__.py").exists()})


class Skill:
    """One skill's scripts, importable while it is entered."""

    def __init__(self, name: str, folder: str, modules: dict[str, str]):
        self.name = name
        self.dir = TECH / folder / "scripts"
        self._want = modules                # {attribute: module name}, imported on load()
        self._mods: dict[str, object] = {}  # this skill's modules, while it is not entered
        self._stash: list[dict] = []
        self.loaded = False

    def __enter__(self) -> "Skill":
        self._stash.append({k: sys.modules.pop(k) for k in list(sys.modules) if _shared(k)})
        sys.modules.update(self._mods)
        sys.path.insert(0, str(self.dir))
        return self

    def __exit__(self, *exc) -> None:
        self._mods = {k: sys.modules.pop(k) for k in list(sys.modules) if _shared(k)}
        if str(self.dir) in sys.path:
            sys.path.remove(str(self.dir))
        sys.modules.update(self._stash.pop())

    def load(self) -> "Skill":
        if not self.loaded:
            with self:
                for attr, mod in self._want.items():
                    setattr(self, attr, importlib.import_module(mod))
            self.loaded = True
        return self


CP = Skill("ChartPattern", "ChartPattern", {"K": "config", "D": "data", "R": "rules", "MK": "market", "OV": "overlay",
                                            "P": "patterns", "S": "scan", "C": "chart"})
EG = Skill("EarningsGrowth", "EarningsGrowth", {"K": "config", "D": "data", "R": "rules", "S": "scan", "C": "chart"})
SHARED = _stems(CP.dir) | _stems(EG.dir)     # the module names the two skills use


def _shared(module: str) -> bool:
    return module.split(".")[0] in SHARED


def load() -> None:
    CP.load()
    EG.load()
