# Complete query–model matrix

This matrix maps **all six query groups (Q1–Q6) against all four WDS models**. It is an applicability and execution-planning matrix, not a table of verifier outcomes.

## 1. Overview matrix

| Query | Property group | Baseline | Attack | Defended recovery | Assumption-aware |
|---|---|---|---|---|---|
| Q1 | Structural and operational | **Q1/B** | **Q1/A** | **Q1/D** | **Q1/AA** |
| Q2 | Assumption consistency | N/A | N/A | N/A | **Q2/AA** |
| Q3 | Security behaviour | N/A | **Q3/A** | **Q3/D** | **Q3/AA** |
| Q4 | Control inhibition | N/A | N/A | **Q4/D** | **Q4/AA** |
| Q5 | Recovery qualification | N/A | N/A | **Q5/D** | **Q5/AA** |
| Q6 | Temporal properties | **Q6/B** | **Q6/A** | **Q6/D** | **Q6/AA** |

Legend:
- **B** = `WDS_Baseline.xml`
- **A** = `WDS_Attack.xml`
- **D** = `WDS_Attack_with_Defended_Recovery.xml`
- **AA** = `WDS_Attack_with_Defended_Recovery_AssumptionAware.xml`
- **N/A** = the model does not implement the feature needed for that query group. N/A is not a failed property.

## 2. Detailed 24-cell matrix

| Query | Baseline | Attack | Defended recovery | Assumption-aware |
|---|---|---|---|---|
| Q1 | Applicable: Q1/B | Applicable: Q1/A | Adapted: Q1/D | Adapted: Q1/AA |
| Q2 | N/A: no assumption register | N/A: no assumption register | N/A: no explicit assumption register | Applicable: Q2/AA |
| Q3 | N/A: no attacker model | Applicable: Q3/A | Adapted: Q3/D | Adapted: Q3/AA |
| Q4 | N/A: no inhibit state | N/A: no inhibit state | Applicable: Q4/D | Applicable: Q4/AA |
| Q5 | N/A: no recovery monitor | N/A: no recovery monitor | Applicable: Q5/D | Applicable: Q5/AA |
| Q6 | Applicable: Q6/B | Adapted: Q6/A | Adapted: Q6/D | Adapted: Q6/AA |

**Execution count:** 13 applicable cells and 11 N/A cells. The six query groups are therefore mapped against all four models, but only the applicable cells should be executed.

## 3. What each query group compares

| Query | Baseline | Attack | Defended recovery | Assumption-aware |
|---|---|---|---|---|
| Q1 | Tank bounds; pump reachability | Tank bounds; pump reachability | Tank bounds; inhibit/pump safety; pump reachability | Same defended-state checks |
| Q2 | — | — | — | Component and relationship assumption flags; three-sample parameter; selected interlock implications |
| Q3 | — | Attack/overflow reachability | Attack, inhibit, and pump-off interaction reachability | Same attack/defence interaction checks |
| Q4 | — | — | Inhibit prevents pump operation; inhibit reachable | Same inhibition checks |
| Q5 | — | — | Recovery counter bound; completion count; inhibit cleared on completion; completion reachable | Same recovery checks |
| Q6 | Tank bound and pump-state invariant | Attack and overflow reachability | Attack/inhibit, recovery, and overflow reachability | Same defended milestones |

The detailed formulas are maintained in [`queries/ALL_QUERIES_MASTER.md`](../queries/ALL_QUERIES_MASTER.md). The matrix runner materializes model-specific `.q` files from its embedded query definitions and records raw results under `results/matrix/`.

## 4. Important comparison constraints

1. **Applicability is not a result.** N/A cells are excluded from pass/fail counts.
2. **Adapted formulas need cautious interpretation.** Compare their shared property intent, not the surface syntax alone.
3. **Q2 is not evidence that assumptions are true in the physical deployment.** It checks declared flags and a limited set of encoded implications.
4. **Q6 is not yet a uniform bounded-timing experiment.** Its current variants include state invariants and reachability milestones. Do not interpret them as directly comparable response-time measurements.
5. **No verification outcomes are asserted here.** Populate result columns only after running the verifier and inspecting each raw log.

## 5. Result recording template

Use the following columns in the experimental results dataset:

| Model | Query | Applicability | Verifier outcome | Runtime | UPPAAL version | Evidence log |
|---|---|---|---|---:|---|---|
| Baseline | Q1 | Applicable | Pending | Pending | Pending | Pending |
| Baseline | Q2 | N/A | — | — | — | — |
| Attack | Q1 | Applicable | Pending | Pending | Pending | Pending |
| Defended | Q4 | Applicable | Pending | Pending | Pending | Pending |
| Assumption-aware | Q2 | Applicable | Pending | Pending | Pending | Pending |

Expand this template to all 24 cells before collecting results. Use only verifier-supported outcomes (satisfied, not satisfied/counterexample, error, or inconclusive); never convert a type-check or syntax error into a property failure.
