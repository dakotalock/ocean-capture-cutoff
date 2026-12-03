#!/usr/bin/env python3
"""Synthetic operating-point screen for fixed-volume direct ocean capture."""
from dataclasses import dataclass
from itertools import product, combinations
import csv
from pathlib import Path
import math

KG_PER_MOL_CO2 = .0440095
FEED_MOL_DIC_PER_M3 = 2.1


@dataclass(frozen=True)
class Mode:
    name: str
    extraction: float
    electricity: float   # incremental kWh / m3 of feed; declared full boundary
    nonpower: float = 0  # incremental kg CO2e / m3

    def __post_init__(self):
        if not (all(math.isfinite(v) for v in (self.extraction, self.electricity, self.nonpower))
                and 0 <= self.extraction <= 1 and self.electricity >= 0 and self.nonpower >= 0):
            raise ValueError("Invalid mode.")

    def gross(self, feed=FEED_MOL_DIC_PER_M3):
        if not math.isfinite(feed) or feed < 0:
            raise ValueError("Feed must be nonnegative.")
        return feed * KG_PER_MOL_CO2 * self.extraction

    def value(self, refill_and_storage, grid, feed=FEED_MOL_DIC_PER_M3):
        if not (0 <= refill_and_storage <= 1 and math.isfinite(grid) and grid >= 0):
            raise ValueError("Invalid realization or grid intensity.")
        return self.gross(feed) * refill_and_storage - self.nonpower - self.electricity * grid


MODES = (
    Mode("off", 0, 0), Mode("25 percent", .25, .020), Mode("50 percent", .50, .055),
    Mode("75 percent", .75, .100), Mode("90 percent", .90, .160)
)


def crossover(low, high, realization, feed=FEED_MOL_DIC_PER_M3):
    """Maximum grid intensity for positive *incremental* benefit of high vs low."""
    delta_e = high.electricity-low.electricity
    if not delta_e > 0:
        raise ValueError("Crossover form requires strictly more electricity.")
    return (high.value(realization, 0, feed)-low.value(realization, 0, feed))/delta_e


def envelope(modes, realization, grid):
    return max(modes, key=lambda m: m.value(realization, grid))


def favorable_upper(mode, realization_upper, grid_lower, electricity_lower=None,
                    nonpower_lower=None, feed_upper=FEED_MOL_DIC_PER_M3):
    """An optimistic outer bound for fixed mode/fraction and rectangular uncertainty."""
    overrides = (electricity_lower, nonpower_lower)
    if any(x is not None and (not math.isfinite(x) or x < 0) for x in overrides):
        raise ValueError("Cost lower bounds must be nonnegative and finite.")
    e, n = (mode.electricity if electricity_lower is None else electricity_lower,
            mode.nonpower if nonpower_lower is None else nonpower_lower)
    return Mode(mode.name, mode.extraction, e, n).value(realization_upper, grid_lower, feed_upper)


def write_tables(directory):
    with (directory / "scenarios.csv").open("w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(("kind", "mode", "feed_DIC_mol_m3", "extracted_fraction", "kWh_m3",
                    "gross_kg_m3", "realization_fraction", "grid_kg_CO2e_kWh", "net_kg_CO2e_m3", "best"))
        for realization, grid in product((.3,.7,1.), (0,.10,.20,.30,.40,.50,.80,1.)):
            best = envelope(MODES,realization,grid)
            for m in MODES:
                w.writerow(("synthetic", m.name, FEED_MOL_DIC_PER_M3, m.extraction,
                            m.electricity, f"{m.gross():.9f}", realization, grid,
                            f"{m.value(realization,grid):.9f}", int(m is best)))
    with (directory / "crossovers.csv").open("w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(("kind", "lower_mode", "higher_mode", "realization", "threshold_kg_CO2e_kWh"))
        for a,b in combinations(MODES,2):
            w.writerow(("synthetic",a.name,b.name,.7,f"{crossover(a,b,.7):.9f}"))


if __name__ == "__main__":
    write_tables(Path(__file__).resolve().parent)
