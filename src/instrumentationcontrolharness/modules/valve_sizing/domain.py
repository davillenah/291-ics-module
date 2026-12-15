"""Kv and Cv of a liquid control valve from their definitions. Pure: no formatting."""
from dataclasses import dataclass

WATER_DENSITY = 1000.0  # kg/m3, the reference of the definition of Kv
CV_PER_KV = 1.156  # Cv (US gal/min at 1 psi) per Kv (m3/h at 1 bar), by unit conversion


@dataclass(frozen=True)
class Sizing:
    kv_max: float
    kv_min: float
    cv_max: float
    cv_min: float
    size: object  # the chosen catalogue entry, or None
    opening_max: object  # fraction of the rated Cv at the maximum flow, linear characteristic
    opening_min: object
    rangeable: bool  # the minimum flow stays above the declared lowest opening


def kv(flow_m3_h, drop_bar, density_kg_m3):
    """Kv = Q sqrt((rho / rho0) / dp): m3/h of water at 1 bar of drop."""
    return flow_m3_h * ((density_kg_m3 / WATER_DENSITY) / drop_bar) ** 0.5


def size_valve(valve, catalogue, opening):
    k_max = kv(valve.flow_max_m3_h, valve.drop_max_bar, valve.density_kg_m3)
    k_min = kv(valve.flow_min_m3_h, valve.drop_min_bar, valve.density_kg_m3)
    c_max, c_min = k_max * CV_PER_KV, k_min * CV_PER_KV
    size = next((s for s in sorted(catalogue, key=lambda s: s.rated_cv) if c_max <= opening.highest * s.rated_cv), None)
    if size is None:
        return Sizing(k_max, k_min, c_max, c_min, None, None, None, False)
    low, high = c_min / size.rated_cv, c_max / size.rated_cv
    return Sizing(k_max, k_min, c_max, c_min, size, high, low, low >= opening.lowest)
