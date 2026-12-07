# Master UPPAAL Query Catalogue

**Purpose:** single-file reference containing all six query groups and every currently applicable model-specific query variant for the four WDS models.

**Important:** this is a catalogue, not a directly executable `.q` file. It contains formulas for different model variants, and many identifiers do not exist in every model. Do not paste the entire file into UPPAAL at once. Copy only the query block for the selected model and query group into a working `.q` file.

## Model identifiers

| Model ID | UPPAAL model |
|---|---|
| `baseline` | `models/WDS_Baseline.xml` |
| `attack` | `models/WDS_Attack.xml` |
| `defended` | `models/WDS_Attack_with_Defended_Recovery.xml` |
| `assumption_aware` | `models/WDS_Attack_with_Defended_Recovery_AssumptionAware.xml` |

## Applicability matrix

| Query group | Baseline | Attack | Defended recovery | Assumption-aware |
|---|---|---|---|---|
| Q1 Structural and operational | DIRECT | DIRECT | ADAPTED | ADAPTED |
| Q2 Assumption consistency | N/A | N/A | N/A | DIRECT |
| Q3 Security behaviour | N/A | DIRECT | ADAPTED | ADAPTED |
| Q4 Control inhibition | N/A | N/A | DIRECT | DIRECT |
| Q5 Recovery qualification | N/A | N/A | DIRECT | DIRECT |
| Q6 Temporal properties | DIRECT | ADAPTED | ADAPTED | ADAPTED |

- **DIRECT:** query intent is expressed using constructs declared by the model.
- **ADAPTED:** query is specialized to the model's available state.
- **N/A:** the required feature is absent; this is not a failed verification.

---

## Q1 — Structural and operational properties

### Q1 / baseline

Model: `models/WDS_Baseline.xml`

```text
A[] tank_level >= 0 && tank_level <= 100
E<> pump_on
```

### Q1 / attack

Model: `models/WDS_Attack.xml`

```text
A[] tank_level >= 0 && tank_level <= 100
E<> pump_on
```

### Q1 / defended recovery

Model: `models/WDS_Attack_with_Defended_Recovery.xml`

```text
A[] tank_level >= 0 && tank_level <= 100
A[] (control_inhibit imply !pump_on)
E<> pump_on
```

### Q1 / assumption-aware

Model: `models/WDS_Attack_with_Defended_Recovery_AssumptionAware.xml`

```text
A[] tank_level >= 0 && tank_level <= 100
A[] (control_inhibit imply !pump_on)
E<> pump_on
```

---

## Q2 — Assumption consistency

### Q2 / assumption-aware only

Model: `models/WDS_Attack_with_Defended_Recovery_AssumptionAware.xml`

```text
A[] (A_C1_SENSOR_PERIOD && A_C2_LINK_DELAY &&
     A_C3_IDS_CLASSIFICATION && A_C4_THREE_CLEAN_RECOVERY &&
     A_C5_PUMP_INTERLOCK && A_C6_PLC_ADMITTED_SAMPLE)
A[] (A_R1_SENSOR_LINK_HANDSHAKE && A_R2_LINK_IDS_ORDER &&
     A_R3_IDS_RECOVERY_ORDER && A_R4_IDS_PLC_ORDER &&
     A_R5_MONITOR_PUMP_OFF_HANDSHAKE)
A[] (A_C4_THREE_CLEAN_RECOVERY imply REQUIRED_CLEAN_SAMPLES == 3)
A[] (A_C5_PUMP_INTERLOCK imply (control_inhibit imply !pump_on))
A[] (A_R5_MONITOR_PUMP_OFF_HANDSHAKE imply (control_inhibit imply !pump_on))
```

**Interpretation limit:** these formulas inspect the explicit assumption-register flags and one declared parameter/behavioural implication. They do not prove that the real deployment satisfies the assumptions.

---

## Q3 — Security behaviour

### Q3 / attack

Model: `models/WDS_Attack.xml`

```text
E<> attack_success
E<> tank_overflow
```

### Q3 / defended recovery

Model: `models/WDS_Attack_with_Defended_Recovery.xml`

```text
E<> attack_success
E<> (attack_success && control_inhibit)
E<> (attack_success && !pump_on)
```

### Q3 / assumption-aware

Model: `models/WDS_Attack_with_Defended_Recovery_AssumptionAware.xml`

```text
E<> attack_success
E<> (attack_success && control_inhibit)
E<> (attack_success && !pump_on)
```

---

## Q4 — Control inhibition

### Q4 / defended recovery

Model: `models/WDS_Attack_with_Defended_Recovery.xml`

```text
A[] (control_inhibit imply !pump_on)
A[] (pump_on imply !control_inhibit)
E<> control_inhibit
```

### Q4 / assumption-aware

Model: `models/WDS_Attack_with_Defended_Recovery_AssumptionAware.xml`

```text
A[] (control_inhibit imply !pump_on)
A[] (pump_on imply !control_inhibit)
E<> control_inhibit
E<> (control_inhibit && pump_on)
```

The final formula is a negative reachability check: it should be NOT SATISFIED while the pump-interlock assumption is enabled. If `A_C5_PUMP_INTERLOCK` is deliberately disabled, the formula is intended to expose the resulting unsafe behaviour.

---

## Q5 — Recovery qualification

### Q5 / defended recovery

Model: `models/WDS_Attack_with_Defended_Recovery.xml`

```text
A[] clean_count <= REQUIRED_CLEAN_SAMPLES
A[] (recovery_complete imply clean_count == REQUIRED_CLEAN_SAMPLES)
A[] (recovery_complete imply !control_inhibit)
E<> recovery_complete
```

### Q5 / assumption-aware

Model: `models/WDS_Attack_with_Defended_Recovery_AssumptionAware.xml`

```text
A[] clean_count <= REQUIRED_CLEAN_SAMPLES
A[] (recovery_complete imply clean_count == REQUIRED_CLEAN_SAMPLES)
A[] (recovery_complete imply !control_inhibit)
E<> recovery_complete
```

---

## Q6 — Temporal properties

### Q6 / baseline

Model: `models/WDS_Baseline.xml`

```text
A[] tank_level >= 0 && tank_level <= 100
A[] (pump_on imply tank_level >= 0)
```

### Q6 / attack

Model: `models/WDS_Attack.xml`

```text
E<> attack_success
E<> tank_overflow
```

### Q6 / defended recovery

Model: `models/WDS_Attack_with_Defended_Recovery.xml`

```text
E<> (attack_success && control_inhibit)
E<> recovery_complete
E<> tank_overflow
```

### Q6 / assumption-aware

Model: `models/WDS_Attack_with_Defended_Recovery_AssumptionAware.xml`

```text
E<> (attack_success && control_inhibit)
E<> recovery_complete
E<> tank_overflow
```

**Important qualification:** the current Q6 variants are not a uniform set of bounded-response-time properties. They combine state-bound checks and milestone reachability according to the constructs currently exposed by each model. Do not report them as a direct timing-performance comparison. A true bounded timing comparison requires a separately defined temporal obligation and validated clock references in each model.

---

## Running and recording queries

For a single block, save its formulas to a temporary query file, for example `/tmp/Q1_baseline.q`, then run:

```bash
./uppaal-5.0.0-linux64/bin/verifyta \
  models/WDS_Baseline.xml \
  /tmp/Q1_baseline.q
```

For the planned matrix execution, use:

```bash
python3 scripts/run_query_matrix.py \
  --verifyta ./uppaal-5.0.0-linux64/bin/verifyta
```

Preserve the exact model, query, UPPAAL version, command, raw verifier output, and return code for every run. A parser/type-check/licensing error is not a counterexample. An executed query is not automatically a satisfied property; inspect the verifier's actual result.

## Current limitations to resolve before publication

1. The master catalogue reflects the current model-specific formulas in the matrix runner; it is not a claim that every formula has already passed UPPAAL type checking.
2. Q1/Q6 contain some overlapping state-bound or reachability checks. The final experimental protocol should remove duplication or justify distinct research purposes.
3. The baseline Q6 formulas do not currently express a meaningful clock-bound property; the group name should not be interpreted as proof of bounded timing.
4. Q2 checks configured flags. It does not validate the truth of environmental assumptions.
5. The defended/assumption-aware recovery queries do not independently establish that every disqualifying observation resets the counter; that behaviour needs a dedicated query and model review.
