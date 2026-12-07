# Results audit and correction plan

Audit date: 2026-12-07  
Branch inspected: `main`

## Executive finding

The repository contains useful verifier evidence, but the existing results are **not yet a coherent, reproducible four-model comparison**. Several logs are from different query/model revisions, and the matrix runner output is stale relative to later model corrections and terminal experiments.

This document distinguishes:
- **Committed repository evidence**: logs and manifests currently stored in Git.
- **Conversation-provided terminal evidence**: verifier output supplied by the researcher in the working conversation.
- **Pending evidence**: experiments that must be rerun and committed before publication.

Do not combine these categories as though they came from one reproducible experiment batch.

## 1. Four model variants

| ID | Model | Current role |
|---|---|---|
| M1 | `models/WDS_Baseline.xml` | Nominal operation |
| M2 | `models/WDS_Attack.xml` | Adversarial measurement injection |
| M3 | `models/WDS_Attack_with_Defended_Recovery.xml` | Attack with detection, inhibition and recovery |
| M4 | `models/WDS_Attack_with_Defended_Recovery_AssumptionAware.xml` | Defended model with explicit assumption register |

## 2. Evidence currently committed

| Model | Committed log | What it establishes | Audit status |
|---|---|---|---|
| Baseline | `results/Baseline/Q1_verification.log` | None: log contains undeclared identifiers and parser errors from an incompatible query | INVALID EXECUTION; preserve as diagnostic |
| Attack | `results/Attack/Q1_verification.log` | Four formulas in the historical Q1 query file were satisfied | HISTORICAL; model predates the later attacker-handshake correction |
| Attack + Defender Recovery | `results/Attack_Defended/Q1_verification.log` | Four formulas in the historical Q1 query file were satisfied | HISTORICAL; does not establish all Q3–Q6 properties |
| Assumption-Aware | `results/AssumptionAware/Q1_verification.log` | Four formulas in the historical Q1 query file were satisfied | HISTORICAL; separate from 21-query master run |
| Assumption-Aware | `results/AssumptionAware/Q_overflow.log` | `E<> tank_overflow` was NOT SATISFIED | VALID OBSERVED OUTCOME for the model revision used in that run; confirm hash before final comparison |

## 3. Matrix-runner audit

The files `results/matrix/summary.md`, `summary.csv`, and `run-manifest.csv` record a run at 2026-12-07T11:39:14.111961Z.

The manifest records:
- Baseline Q1 and Q6 as SATISFIED.
- Attack Q3 and Q6 as NOT_SATISFIED.
- Defended Q1, Q3, Q4, Q5 as SATISFIED and Q6 as NOT_SATISFIED.
- Assumption-aware Q1–Q5 as SATISFIED and Q6 as NOT_SATISFIED.

However, the Attack rows use model SHA-256 `5d74e673e23ccfda7c6f4293b53e643d54102484d250b33d5e39fd698fddf0d3`. The current repository revision after the attacker-handshake correction is different. Therefore the historical Attack Q3/Q6 classifications cannot be presented as outcomes of the corrected model.

The matrix runner also runs Q1/Q6 formula sets that are model-specialized. `SATISFIED` or `NOT_SATISFIED` at group level describes all formulas in that group's generated query file only if each file contains a single formula. Inspect per-cell raw logs and generated query content before describing a group result.

## 4. Later terminal evidence supplied by the researcher

The following outputs were supplied after the matrix run and are recorded here as conversation-provided evidence. The corresponding raw logs have not all been committed with model/query hashes.

### 4.1 Corrected Attack model diagnostic

On the corrected `WDS_Attack.xml`, the researcher ran `/tmp/Q_attack_diagnostic.q` containing:

```text
E<> attack_success
E<> pump_on
E<> (attack_success && pump_on)
```

All three formulas were reported **SATISFIED**. This confirms reachability for the corrected attack-model revision.

### 4.2 Overflow reachability comparison

The researcher reported:
- Corrected Attack model: `E<> tank_overflow` — **SATISFIED**.
- Assumption-Aware defended model: `E<> tank_overflow` — **NOT SATISFIED**.

This is the most important current comparative observation. It is not yet a complete reproducible comparison because the Attack run output is not in the committed result folder, and the model/query hashes and UPPAAL build metadata are not recorded beside both logs.

### 4.3 Assumption-Aware master query execution

The researcher ran `queries/AssumptionAware_All_Q1-Q6.q` against the Assumption-Aware model:
- 20 of 21 formulas were reported SATISFIED.
- Formula 21, `E<> tank_overflow`, was reported NOT SATISFIED.

This run must be treated as its own query suite. The 20/21 count is not a count of 20 independent properties: some formulas duplicate earlier properties or are logically related. Q2 flags are configured assumptions, not empirical validation of their premises.

## 5. Corrected interpretation of overflow

Use the following two complementary formulas:

```text
E<> tank_overflow
A[] !tank_overflow
```

Their logical relationship is complementary for the same model/state predicate:
- If `E<> tank_overflow` is SATISFIED, then `A[] !tank_overflow` is NOT SATISFIED.
- If `E<> tank_overflow` is NOT SATISFIED, then `A[] !tank_overflow` is SATISFIED, subject to the same model, query semantics and completed verification.

The currently reported results support:
- Attack: overflow reachable.
- Assumption-Aware defended: overflow not reachable.

The second result is conditional on the model's idealized IDS classification, synchronization order, interlock, thresholds and other encoded assumptions. It is not a physical-system safety guarantee.

## 6. Required fresh reruns

Run all four models from the same repository commit and UPPAAL installation. Save each run's exact query, log, exit status, model hash and query hash.

Minimum common comparison set:

| Property ID | Formula | Baseline | Attack | Defended | Assumption-aware |
|---|---|---|---|---|---|
| P1 | `A[] tank_level >= 0 && tank_level <= 100` | RUN | RUN | RUN | RUN |
| P2 | `E<> pump_on` | RUN | RUN | RUN | RUN |
| P3 | `E<> attack_success` | N/A | RUN | RUN | RUN |
| P4 | `E<> (attack_success && pump_on)` | N/A | RUN | RUN | RUN |
| P5 | `E<> tank_overflow` | RUN | RUN | RUN | RUN |
| P6 | `A[] !tank_overflow` | RUN | RUN | RUN | RUN |
| P7 | `A[] (control_inhibit imply !pump_on)` | N/A | N/A | RUN | RUN |
| P8 | `E<> recovery_complete` | N/A | N/A | RUN | RUN |
| P9 | `A[] not deadlock` | RUN | RUN | RUN | RUN |

N/A means the queried feature does not exist in that configuration; explain the model-level reason. Before execution, verify that each formula's identifiers exist in the target model. If the baseline/attack variants use different variable names, record the equivalent formula explicitly and flag it as adapted rather than silently changing the meaning.

## 7. Required evidence layout

For every execution, commit:
- `model.xml` reference and SHA-256;
- exact `.q` file and SHA-256;
- unedited raw `verifyta.log`;
- UPPAAL version/build;
- command line and UTC timestamp;
- exit code;
- result classification (SATISFIED, NOT SATISFIED, ERROR, INCONCLUSIVE, N/A);
- witness/counterexample trace when generated.

Recommended layout:

```text
results/
  audit/
    RESULTS_AUDIT.md
    comparison-template.csv
  reproduced/
    <run-id>/
      metadata.json
      models.sha256
      queries/
      logs/
      traces/
```

Do not overwrite historical failed logs. Move/label them as historical diagnostics in a separate commit if reorganizing directories.

## 8. Publication recommendation

Until the fresh common-property rerun is complete:
1. Report the overflow attack/defence observation as preliminary model-checking evidence.
2. Do not report the old six-group matrix as a finalized experimental comparison.
3. Do not claim that all four models have passed the same set of properties.
4. Do not infer cross-model improvement from raw counts of satisfied queries.
5. Present assumptions and abstraction boundaries alongside the safety claims.
