/* MASTER QUERY FILE — ASSUMPTION-AWARE WDS
   Model: models/WDS_Attack_with_Defended_Recovery_AssumptionAware.xml
   Contains Q1–Q6. Each formula is on one physical line because the UPPAAL
   query-file parser treats line breaks as query boundaries.
   Q2 checks configured assumption-register flags; it does not prove that
   environmental premises hold in a deployed system.
   Q6 contains reachability/state-bound checks, not a uniform bounded-response
   time experiment. These queries have not yet been executed in verifyta.
*/

/* Q1 — STRUCTURAL AND OPERATIONAL PROPERTIES */
/* Q1.1 — Tank level stays within the declared range */
A[] tank_level >= 0 && tank_level <= 100
/* Q1.2 — While control inhibition is active, the pump is off */
A[] (control_inhibit imply !pump_on)
/* Q1.3 — Pump operation is reachable */
E<> pump_on

/* Q2 — ASSUMPTION CONSISTENCY */
/* Q2.1 — All component-level assumption register entries are enabled */
A[] (A_C1_SENSOR_PERIOD && A_C2_LINK_DELAY && A_C3_IDS_CLASSIFICATION && A_C4_THREE_CLEAN_RECOVERY && A_C5_PUMP_INTERLOCK && A_C6_PLC_ADMITTED_SAMPLE)
/* Q2.2 — All relationship-level assumption register entries are enabled */
A[] (A_R1_SENSOR_LINK_HANDSHAKE && A_R2_LINK_IDS_ORDER && A_R3_IDS_RECOVERY_ORDER && A_R4_IDS_PLC_ORDER && A_R5_MONITOR_PUMP_OFF_HANDSHAKE)
/* Q2.3 — The configured recovery threshold equals three clean samples */
A[] (A_C4_THREE_CLEAN_RECOVERY imply REQUIRED_CLEAN_SAMPLES == 3)
/* Q2.4 — The declared pump interlock is consistent with the inhibit state */
A[] (A_C5_PUMP_INTERLOCK imply (control_inhibit imply !pump_on))
/* Q2.5 — The monitor/pump handshake assumption is consistent with inhibition */
A[] (A_R5_MONITOR_PUMP_OFF_HANDSHAKE imply (control_inhibit imply !pump_on))

/* Q3 — SECURITY BEHAVIOUR */
/* Q3.1 — Successful attack is reachable */
E<> attack_success
/* Q3.2 — Successful attack and control inhibition can co-occur */
E<> (attack_success && control_inhibit)
/* Q3.3 — Successful attack can co-occur with the pump being off */
E<> (attack_success && !pump_on)

/* Q4 — CONTROL INHIBITION */
/* Q4.1 — Inhibition always prevents pump operation */
A[] (control_inhibit imply !pump_on)
/* Q4.2 — Pump operation is never concurrent with inhibition */
A[] (pump_on imply !control_inhibit)
/* Q4.3 — An inhibited state is reachable */
E<> control_inhibit

/* Q5 — RECOVERY QUALIFICATION */
/* Q5.1 — Recovery counter never exceeds the configured threshold */
A[] clean_count <= REQUIRED_CLEAN_SAMPLES
/* Q5.2 — Recovery completion is associated with the required count */
A[] (recovery_complete imply clean_count == REQUIRED_CLEAN_SAMPLES)
/* Q5.3 — Recovery completion implies inhibition has been cleared */
A[] (recovery_complete imply !control_inhibit)
/* Q5.4 — Recovery completion is reachable */
E<> recovery_complete

/* Q6 — TEMPORAL / MILESTONE PROPERTIES */
/* Q6.1 — Attack and control inhibition can co-occur */
E<> (attack_success && control_inhibit)
/* Q6.2 — Recovery completion is reachable */
E<> recovery_complete
/* Q6.3 — Tank overflow is reachable */
E<> tank_overflow
