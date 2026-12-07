# Composition semantics and traceability

## System composition
A system model composes component behaviours and relationship/interface behaviours. State participating instances, endpoint pairing, synchronizing channels, shared variables and update ownership, timing interactions, and deadlock treatment.

## Assumption/guarantee obligations
For provider p, consumer q, and relationship r, the intended obligation is G_p(r) ⊨ A_q(r). Define this relation over the selected semantics. It may require checking all admissible provider traces, refinement, or a monitor. Until defined and checked, classify the obligation as specified but not discharged.

## Conflict handling
Distinguish syntactic conflict (contradictory declarations), semantic conflict (no trace satisfies combined constraints), interface mismatch (incompatible types/protocols), and timing conflict (incompatible intervals/deadlines). Do not silently remove conflicting assumptions to make a model analyzable.

## Traceability
Metamodel → timed automata → verification properties → evidence. For each link, record identifiers and versions. Traceability makes artifacts auditable; it does not imply equivalence of source and target semantics.

## Evidence statuses
Use explicit statuses: planned, implemented, executed, passed, failed, inconclusive, not applicable, and not checked. An outcome without exact model hash, query hash, tool version, and raw output is not reproducible evidence.
