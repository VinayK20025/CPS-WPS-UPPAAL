# Mapping the metamodel to timed automata

## Target formalism
Use a timed automaton TA=(L,l0,X,V,E,Inv), where L is locations, l0 initial location, X clocks, V discrete variables, E edges, and Inv location invariants. Each edge has a source, target, guard, action/update, and optional synchronization label. Fix the exact UPPAAL subset and version used in implementation.

## Mapping principles
1. Preserve stable identifiers between source model and derived automata.
2. Make every abstraction and auxiliary state explicit.
3. State variable/clock ownership, synchronization direction, and update ordering.
4. Do not treat prose assumptions as executable constraints.
5. Record constructs unsupported by the selected UPPAAL subset.

## Construct mapping
| Metamodel construct | Timed-automata realization | Required note |
|---|---|---|
| Component | Template or justified shared automaton | State ownership and instantiation |
| Behaviour state | Location | Source behaviour identifier |
| Behaviour transition | Edge | Guard, update, synchronization |
| Temporal constraint | Clock, guard, invariant, or monitor | Units and endpoint semantics |
| Component assumption | Guard, invariant, environment constraint, or monitor | Component and enforcement method |
| Relationship assumption | Channel protocol, link automaton, guard, or monitor | Endpoints and interaction semantics |
| Security event | Event/channel/variable and transition | Adversary capability and trigger |
| Response | Controller/defence transition or monitor | Trigger and effect |
| Recovery qualification | Monitor automaton or controller state | Reset and completion criteria |
| Verification property | UPPAAL query | Exact model/query version |

## Mapping classifications
Classify each mapping as direct, monitor-based, shared-state/synchronization-based, abstracted, or unsupported. Record source ID, target template/instance and construct, class, rationale, and verification impact.

The mapping is not automatically semantics preserving. A preservation claim requires defined source and target semantics, a correspondence relation, and proof or justified validation argument. Check UPPAAL declaration scope, synchronization type, urgent/committed locations, clock constraints, array bounds, and update ordering. Do not assume one automaton observes another's just-assigned values unless synchronization makes the ordering explicit.
