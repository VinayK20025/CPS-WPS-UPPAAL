
// Q1 — Structural and operational properties
// Model: models/WDS_Baseline.xml

A[] tank_level >= 0 && tank_level <= 100
A[] (pump_on imply tank_level >= 0)
E<> pump_on
E<> Controller.EvaluateLevel
