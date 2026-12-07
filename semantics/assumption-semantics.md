# Assumption semantics

## Scope
An assumption constrains the environment or interaction context in which a component or relationship is specified. The framework distinguishes component assumptions from relationship assumptions because they constrain different semantic objects.

## Component assumptions
A component assumption is attached to one component. It describes an environmental condition or operating premise under which component behaviour is interpreted. For component c, write A_C(c) for its associated assumptions.

## Relationship assumptions
A relationship assumption is attached to one relationship/interface. It constrains interaction between endpoints, such as message delivery, ordering, freshness, integrity, or timing. For relationship r, write A_R(r).

## Satisfaction and violation
For a model execution or trace σ, define satisfaction only after each assumption predicate has a formal interpretation: σ ⊨ a. A trace violates an assumption when its predicate is false under the declared semantics. An assumption may be monitored, enforced, abstractly constrained, or merely documented. These statuses must be distinguished.

## Assumption/guarantee composition
For provider p, consumer q, and relationship r, a contract may be expressed schematically as Guarantee(p,r) ⇒ Assumption(q,r). This notation is not itself a proof rule. A complete semantics must define trace domains, interface mapping, quantification over behaviours, timing interpretation, and nondeterminism.

## Open issues
A concrete implementation must decide how assumptions are represented in UPPAAL: guards, invariants, environment automata, synchronization restrictions, monitor automata, or combinations thereof. These choices can alter the analysed state space and must be documented.
