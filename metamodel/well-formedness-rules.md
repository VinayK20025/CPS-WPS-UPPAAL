# Well-formedness rules

Each rule should define an identifier, category, context, precondition, constraint, severity, diagnostic, and validation status. These are specification-level unless an executable validator is supplied and tested.

## Structural
- **WF-STR-01 Unique identity:** every modeled element has a unique stable identifier.
- **WF-STR-02 Valid relationship endpoints:** each endpoint resolves to an existing component.
- **WF-STR-03 Valid references:** every cross-reference resolves to an element of the declared type.
- **WF-STR-04 Well-typed elements:** every element has a permitted type.

## Assumptions
- **WF-ASM-01 Exclusive scope kind:** each assumption is component-scoped or relationship-scoped, but not both.
- **WF-ASM-02 Component target:** a component-scoped assumption targets exactly one existing component.
- **WF-ASM-03 Relationship target:** a relationship-scoped assumption targets exactly one existing relationship.
- **WF-ASM-04 No dangling scope:** scope references are non-null and resolvable.
- **WF-ASM-05 Formal predicate:** assumptions intended for automated analysis use the declared constraint language.
- **WF-ASM-06 Provenance:** assumptions record source, rationale, and version or explicitly mark provenance unknown.

## Behaviour and timing
- **WF-BHV-01 Ownership:** every behaviour is owned by a valid component or declared interaction.
- **WF-BHV-02 Event consistency:** referenced events/actions are declared in scope.
- **WF-TIM-01 Clock units:** timing values declare common or convertible units.
- **WF-TIM-02 Valid intervals:** lower bound does not exceed upper bound; strictness is explicit.
- **WF-TIM-03 Clock scope:** each timed constraint refers to a clock/event with defined scope.

## Security and recovery
- **WF-SEC-01 Adversary boundary:** adversary capabilities and affected assets are explicitly referenced.
- **WF-SEC-02 Response linkage:** each response is linked to a trigger.
- **WF-REC-01 Recovery criterion:** completion has an explicit machine-interpretable qualification condition.
- **WF-REC-02 Inhibition safety:** inhibit identifies the command/state it constrains.
- **WF-REC-03 Reset behaviour:** events invalidating recovery qualification define the reset effect.

## Verification and traceability
- **WF-VER-01 Property scope:** every property identifies its model scope.
- **WF-VER-02 Assumption dependencies:** relevant assumptions are recorded, or their absence is explicit.
- **WF-TRC-01 Source mapping:** every derived automaton element has a source or is classified auxiliary/abstracted.
- **WF-TRC-02 Evidence linkage:** every reported outcome identifies exact model and query versions.

A rule report should record rule ID, element ID, pass/fail/not-applicable, diagnostic, validator version, model hash, and timestamp. A textual catalog is not evidence that rules have been executed.
