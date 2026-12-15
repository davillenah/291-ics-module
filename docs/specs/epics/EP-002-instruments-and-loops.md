# EP-002 Instruments and loops
Harness: `291-ics-module` · Priority: 1 · Status: in progress

## Goal
Define every instrument and loop of the process.

## Scope
- Instrument data sheets.
- Loop sizing (range, orifice, valves).

## Out of scope
What belongs to another harness: it is reached only through the communication contract (rule 9).

## Stories
- [ ] Research of the discipline.
- [ ] `instrument-list` module.
- [x] `valve-sizing` module, the control valve part of `loop-sizing` (CHG-001 keeps what is open).

## Source in EPC-291
none: written for this harness. Ported once, as in `docs/adr/0006-port-from-epc-291.md`.

## Acceptance
- Every story is done with tests; both languages are generated; no design value is hard-coded.
- Norm values are read from `knowledge/standards` and stay `pending review` until a person approves them.
- The example in `examples/` runs the whole pipeline for what this epic covers (rule 19).
