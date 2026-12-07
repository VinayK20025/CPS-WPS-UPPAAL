# Reference and derived UPPAAL models

- `reference/`: source/reference models retained with provenance and license information.
- `derived/`: paper-specific models derived from reference models or authored for this study.

Document lineage, assumptions, modifications, and abstractions before classifying a model as derived. Embedded historical result annotations are not fresh verifier runs.

The intended WDS architecture includes a physical process/tank, sensor, controller/PLC, pump, communication relationship, adversary, detection/defence, response/interlock, and recovery monitor. The three-clean-observation protocol is specified in `case-study/recovery-scenario.md`. The executable paper-specific model is not yet included.
