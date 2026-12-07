// Q6 — Temporal properties
// Bounded-delay and conditional liveness obligations. The last query is
// conditional on the environment continuing to deliver qualifying samples.

A[] (Network.link_transit imply Network.linkClock <= LINK_MAX_DELAY)
A[] (WaterSensor.sampleClock <= SAMPLE_PERIOD)
A[] (Tank.processClock <= PROCESS_PERIOD)
E<> (attack_success && control_inhibit)
E<> recovery_complete
E<> tank_overflow
