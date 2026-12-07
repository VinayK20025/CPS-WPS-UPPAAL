// Q1 — Structural and operational properties
// Reference: models/derived/WDS_Attack_with_Defended_Recovery_AssumptionAware.xml
// UPPAAL query syntax. Queries are verification objectives, not results.

A[] tank_level >= 0 && tank_level <= 100
A[] clean_count >= 0 && clean_count <= REQUIRED_CLEAN_SAMPLES
A[] (pump_on imply tank_level <= 100)
E<> Adversary.Injecting
E<> Network.link_forged
E<> Controller.EvaluateLevel
A[] not deadlock
