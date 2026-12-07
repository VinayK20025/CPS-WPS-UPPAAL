# Model-query experiment matrix

Run the six query groups against each of the four WDS models using model-specialized query files. The planned 24-cell matrix includes 13 applicable executions and 11 explicit NOT_APPLICABLE cells (models that lack the feature under test).

## Execute

```bash
python3 scripts/run_query_matrix.py --verifyta ./uppaal-5.0.0-linux64/bin/verifyta
```

The runner writes raw logs, hashes, return codes, `run-manifest.csv`, `summary.csv`, and `summary.md` under `results/matrix/`. It never equates an exit code with a satisfied property. Inspect raw logs and distinguish SATISFIED, NOT_SATISFIED, ERROR, INCONCLUSIVE, and NOT_APPLICABLE.

## Models

| ID | Model |
|---|---|
| baseline | models/WDS_Baseline.xml |
| attack | models/WDS_Attack.xml |
| defended | models/WDS_Attack_with_Defended_Recovery.xml |
| assumption_aware | models/WDS_Attack_with_Defended_Recovery_AssumptionAware.xml |

## Planned matrix

| Query | Baseline | Attack | Defended | Assumption-aware |
|---|---|---|---|---|
| Q1 structural/operational | DIRECT | DIRECT | ADAPTED | ADAPTED |
| Q2 assumption consistency | N/A | N/A | N/A | DIRECT |
| Q3 security behaviour | N/A | DIRECT | ADAPTED | ADAPTED |
| Q4 control inhibition | N/A | N/A | DIRECT | DIRECT |
| Q5 recovery qualification | N/A | N/A | DIRECT | DIRECT |
| Q6 temporal properties | DIRECT | ADAPTED | ADAPTED | ADAPTED |

DIRECT means the same property intent is expressed using the model's declared variables. ADAPTED means the property intent is specialized to the model's available state. N/A means the feature is absent by design, not that verification failed.

Q2 checks the assumption-register flags and declared parameter; it does not prove that the real deployment satisfies those assumptions. Q4/Q5 apply only to models with inhibition/recovery. Q6 avoids process-local clock references until those expressions are validated against the installed verifier. Cross-model comparison is valid only when formulas have equivalent semantic scope.
