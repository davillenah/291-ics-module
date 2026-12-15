# Product backlog

Macro backlog: one line per epic. Each epic has its PRD with the stories; the stories enter the sprint backlog only when
the epic is started. `CHG` is a change left open by an earlier modification. Priority: 1 highest. Status: open,
in progress, blocked, done. No project data here.

Scope: instrumentation and control engineering harness. One discipline is finished before the next starts.

## Epics
| ID | Epic | Goal | PRD | Priority | Status |
|---|---|---|---|---|---|
| EP-001 | Foundation | Engine ready and the shared facts of every instrumentation-control study in one design basis, fed by standards data. | `docs/specs/epics/EP-001-foundation.md` | 1 | in progress |
| EP-002 | Instruments and loops | Define every instrument and loop of the process. | `docs/specs/epics/EP-002-instruments-and-loops.md` | 1 | in progress |
| EP-003 | PLC and DCS architecture | Size the control system and its I/O. | `docs/specs/epics/EP-003-plc-and-dcs-architecture.md` | 2 | open |
| EP-004 | Safety systems | Assess and design safety instrumented functions. | `docs/specs/epics/EP-004-safety-systems.md` | 2 | open |
| EP-005 | Deliverables | Issue the documents of the discipline in Spanish and English, rebuilt from templates on every run. | `docs/specs/epics/EP-005-deliverables.md` | 3 | open |
| EP-006 | Contracts and integration | Exchange data with the other harnesses only through the versioned communication contract. | `docs/specs/epics/EP-006-contracts-and-integration.md` | 2 | open |

## Changes
| ID | Change | Impact | Paths | Priority | Status |
|---|---|---|---|---|---|
| CHG-001 | `valve-sizing` (ICS-MC-01): Kv and Cv of liquid control valves from their definitions at the maximum and minimum flow, the smallest catalogue size within the declared highest opening, the minimum flow checked against the lowest opening. Still open: the base standards the owner chose (ISA-5.1, IEC 61511, IEC 60079) and IEC 60534-2-1 for choked flow, cavitation, viscous and piping geometry factors are not in the library; gas and steam service; flow elements. | First calculation of the discipline. | `src/instrumentationcontrolharness/modules/valve_sizing/` | 1 | in progress |
