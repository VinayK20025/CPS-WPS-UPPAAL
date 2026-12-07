# Manuscript outline

**Working title:** Assumption-Aware Timed-Automata Modeling of Security and Recovery in Cyber–Physical Systems  
**Target:** *Software and Systems Modeling* (Springer Nature)

## 1. Introduction
Motivate explicit representation of assumptions, adversary behaviour, security response, and recovery obligations in CPS models. State problem, gap, aim, research questions, contributions, and organization. Keep the contribution centered on modeling and formal analysis.

## 2. Background and related work
Review model-based CPS engineering, assumption-/contract-based modeling, metamodeling, timed automata, interface/composition semantics, traceability, and security/recovery modeling. Compare prior work against constructs actually introduced.

## 3. Assumption-aware CPS metamodel
Define elements, attributes, associations, multiplicities, typing, and identity. Cover components, relationships/interfaces, assumptions, behaviours, security/adversary constructs, recovery, temporal constraints, verification properties, and provenance.

## 4. Well-formedness rules
Define structural and semantic well-formedness: identity/reference integrity; component- and relationship-scoped assumptions; behavioural and temporal consistency; security/recovery consistency; verification/traceability completeness. Give each rule an ID, scope, precondition, constraint, and diagnostic.

## 5. Mapping to timed automata
Define the target formalism and mapping rules for components, behaviours, transitions, clocks, guards, invariants, actions, synchronization, assumptions, security response, recovery, and verification properties. Distinguish direct, monitor-based, shared-state, abstracted, and unsupported constructs.

## 6. Composition semantics and traceability
Specify interface compatibility, synchronization, assumption/guarantee obligations, conflict handling, temporal composition, and traceability from model elements through automata to properties and evidence.

## 7. WDS case study
Describe boundary, components, interfaces, assumptions, threat scenario, detection/response, inhibition, recovery qualification, model instantiation, mapping, and properties.

## 8. Evaluation
Evaluate metamodel coverage, rule application, mapping coverage, composition consistency, verification results, and reproducibility. Separate successful checks, counterexamples, inconclusive outcomes, and unexecuted work.

## 9. Discussion and threats to validity
Discuss expressiveness, abstraction, timing assumptions, parameterization, scalability, case-study limitations, tool dependence, and construct/internal/external validity.

## 10. Conclusion and future work
Summarize contributions against research questions. Treat additional domains, executable transformations, richer contracts, and stronger semantic results as future work unless established.

Sections 3–6 should carry the main technical contribution. The WDS case study demonstrates the method rather than replacing its formal definition.
