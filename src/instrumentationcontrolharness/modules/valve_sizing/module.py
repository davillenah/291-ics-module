"""Plugin facade of the control valve sizing."""
from pathlib import Path

from instrumentationcontrolharness.contracts.envelope import Output
from instrumentationcontrolharness.core import language
from instrumentationcontrolharness.core.formatting import compact
from instrumentationcontrolharness.core.module import Module
from instrumentationcontrolharness.core.storage import read_json
from instrumentationcontrolharness.modules.valve_sizing import domain, parameters

HERE = Path(__file__).parent


def words():
    return read_json(HERE / f"words.{language.current()}.json")


def _n(value, digits=2):
    return compact(round(value, digits))


def _pct(value):
    return compact(round(value * 100))


class ValveSizingModule(Module):
    def parse(self, raw):
        return parameters.parse(raw)

    def compute(self, p, requirements):
        return tuple((v, domain.size_valve(v, p.catalogue, p.opening)) for v in p.valves)

    def outputs(self, p, r):
        rows = [dict(tag=v.tag, kv_max=round(s.kv_max, 3), cv_max=round(s.cv_max, 3), cv_min=round(s.cv_min, 3),
                     size=s.size.size if s.size else None, rated_cv=s.size.rated_cv if s.size else None,
                     opening_max=round(s.opening_max, 3) if s.size else None, rangeable=s.rangeable) for v, s in r]
        return [Output("instrumentation.control_valves", rows, "-")]

    def _problems(self, p, r, w):
        found = [w["matters"]["no_size"].format(tag=v.tag, cv=_n(s.cv_max)) for v, s in r if s.size is None]
        found += [w["matters"]["low_opening"].format(tag=v.tag, opening=_pct(s.opening_min), lowest=_pct(p.opening.lowest))
                  for v, s in r if s.size is not None and not s.rangeable]
        return found

    def markers(self, p, r):
        w = words()
        table = [w["header"], "|---|---|---|---|---|---|---|---|"]
        for v, s in r:
            size = f"{s.size.size} (Cv {_n(s.size.rated_cv, 1)})" if s.size else w["no_size"]
            opening = f"{_pct(s.opening_min)}–{_pct(s.opening_max)}" if s.size else "–"
            table.append(f"| {v.tag} | {v.service} | {_n(v.flow_max_m3_h)} / {_n(v.drop_max_bar)} | {_n(v.flow_min_m3_h)} / {_n(v.drop_min_bar)} | "
                         f"{_n(s.kv_max)} | {_n(s.cv_min)} – {_n(s.cv_max)} | {size} | {opening} |")
        matters = self._problems(p, r, w) + [w["matters"]["scope"]]
        return {"VALVES": str(len(r)), "CATALOGUE": p.catalogue_name, "LOWEST": _pct(p.opening.lowest), "HIGHEST": _pct(p.opening.highest),
                "OPENING_SOURCE": p.opening.source, "TABLE": "\n".join(table),
                "SIZED": str(sum(1 for v, s in r if s.size is not None and s.rangeable)),
                "OPEN_MATTERS": "\n".join(f"- {m}" for m in matters)}

    def serialize(self, p, r):
        return dict(valves=[dict(tag=v.tag, size=s.size.size if s.size else None, rangeable=s.rangeable) for v, s in r])

    def blockers(self, p, r):
        return self._problems(p, r, words())
