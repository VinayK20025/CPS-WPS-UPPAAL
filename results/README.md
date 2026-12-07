# Results evidence

This directory stores unedited UPPAAL verifier outputs and reproducibility metadata.

## Current status

See [audit/RESULTS_AUDIT.md](audit/RESULTS_AUDIT.md) for a review of the historical logs, matrix-runner output, later terminal evidence, and mandatory reruns.

The existing top-level model folders contain historical logs. They are not a complete common-property comparison. In particular:
- The Baseline Q1 log is a type-check/parser failure, not a verification result.
- The Attack Q1 log and old matrix Attack Q3/Q6 rows predate the attacker-handshake correction.
- The Assumption-Aware overflow log records `E<> tank_overflow` as NOT SATISFIED.
- The later Attack overflow SAT result and 3-query attack diagnostic were supplied in the working conversation but have not yet been committed as raw logs with exact hashes.

## Evidence policy

Do not overwrite historical logs. For every new execution, save the exact model and query hashes, UPPAAL version, UTC timestamp, full command, process exit code, unedited output, classification, and witness/counterexample trace when available.

A SATISFIED reachability query means a witness exists. A NOT SATISFIED reachability query means no witness was found. For safety invariants, the interpretation is different: NOT SATISFIED indicates a counterexample.
