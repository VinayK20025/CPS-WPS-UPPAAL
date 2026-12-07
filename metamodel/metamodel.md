# Assumption-aware CPS metamodel

## Purpose
The metamodel represents structural, behavioural, assumption, and temporal information needed to specify and analyse a CPS. It separates assumptions attached to components from assumptions attached to relationships. This is a conceptual specification until a machine-readable schema and executable validator are supplied.

## Abstract signature
\[MM=(C,R,A,B,\Theta,P,V)\]
where C is components, R relationships/interfaces, A assumptions, B behaviours, Θ temporal constraints, P verification properties, and V provenance/traceability records.

Partition assumptions:
\[A=A_C\cup A_R,\qquad A_C\cap A_R=\varnothing.\]
A_C contains component-scoped assumptions; A_R contains relationship-scoped assumptions.

## Core elements
- **Component:** stable identifier, name, type, optional parameters, owned behaviours, and assumption references. Examples: physical process/tank, sensor, controller, pump, attacker, defence.
- **Relationship/interface:** stable identifier, endpoint references, interaction kind, directionality, exchanged data/events, and interface constraints. It can carry assumptions not attributable to either endpoint alone.
- **Assumption:** identifier, predicate/constraint, scope kind, scope target, rationale, provenance, validity conditions, and (where relevant) enforcement/monitoring mechanism. Formal predicates require a declared language.
- **Behaviour:** state/transition specification associated with a component or interaction, identifying states, events, actions, and enabling conditions.
- **Temporal constraint:** timing bound or temporal obligation, with units, endpoint conventions, and referenced event/state.
- **Verification property:** identifier, formal query or requirement, model scope, interpretation, and dependencies.
- **Provenance/traceability:** source/version information and links from source elements to derived automata, properties, and evidence.

## Required structural relationships
A concrete schema must encode component identity/type; relationship endpoints/interface type; assumption kind and exactly one scope target; behaviour ownership and referenced events/variables; temporal constraint ownership/units; property scope/query reference; provenance and traceability references.

## Scope constraints
\[\forall a\in A_C:\ scope(a)\in C,\qquad \forall a\in A_R:\ scope(a)\in R.\]
The sets are disjoint by construction. A concrete implementation must additionally specify identity, cardinality, type, nullability, and cross-reference rules.

## Conformance status
This document is not an Ecore metamodel, UML profile, JSON Schema, parser, or executable validator. Those are implementation choices and must be documented if added.
