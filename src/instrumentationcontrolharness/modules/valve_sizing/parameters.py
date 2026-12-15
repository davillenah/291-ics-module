"""Inputs of the valve sizing: the valves with their duty, the opening range and the catalogue."""
from dataclasses import dataclass

from instrumentationcontrolharness.core.errors import ParameterError
from instrumentationcontrolharness.core.parameters import ParameterReader


@dataclass(frozen=True)
class Valve:
    tag: str
    service: str
    density_kg_m3: float
    flow_max_m3_h: float
    drop_max_bar: float  # pressure drop across the valve at the maximum flow
    flow_min_m3_h: float
    drop_min_bar: float


@dataclass(frozen=True)
class Entry:
    size: str
    rated_cv: float


@dataclass(frozen=True)
class Opening:
    lowest: float
    highest: float
    source: str


@dataclass(frozen=True)
class Parameters:
    valves: tuple
    catalogue_name: str
    catalogue: tuple
    opening: Opening


def _valve(x):
    valve = Valve(x.text("tag"), x.text("service"), x.number("density_kg_m3", 1, 25000), x.number("flow_max_m3_h", 1e-6),
                  x.number("drop_max_bar", 1e-4), x.number("flow_min_m3_h", 1e-6), x.number("drop_min_bar", 1e-4))
    if valve.flow_min_m3_h > valve.flow_max_m3_h:
        raise ParameterError(f"{x._where('flow_min_m3_h')}: above the maximum flow")
    return valve


def parse(raw):
    root = ParameterReader(raw, "valve-sizing")
    valves = tuple(_valve(x) for x in root.items("valves"))
    tags = [v.tag for v in valves]
    if not valves or len(set(tags)) != len(tags):
        raise ParameterError("valve-sizing.valves: at least one valve, each with its own tag")
    cat, op = root.section("catalogue"), root.section("opening")
    entries = tuple(Entry(e.text("size"), e.number("rated_cv", 1e-3)) for e in cat.items("sizes"))
    if not entries:
        raise ParameterError("valve-sizing.catalogue.sizes: at least one size")
    opening = Opening(op.number("lowest", 0, 1), op.number("highest", 0.01, 1), op.text("source"))
    if opening.lowest >= opening.highest:
        raise ParameterError("valve-sizing.opening: the lowest opening must be below the highest")
    return Parameters(valves, cat.text("name"), entries, opening)
