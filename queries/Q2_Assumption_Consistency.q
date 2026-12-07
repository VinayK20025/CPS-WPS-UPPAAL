// Q2 — Assumption consistency
// Component assumptions (A_C) and relationship assumptions (A_R) are
// configuration premises. The following queries check their declared flags;
// they do not prove that the real deployment satisfies these assumptions.

A[] (A_C1_SENSOR_PERIOD && A_C2_LINK_DELAY &&
     A_C3_IDS_CLASSIFICATION && A_C4_THREE_CLEAN_RECOVERY &&
     A_C5_PUMP_INTERLOCK && A_C6_PLC_ADMITTED_SAMPLE)

A[] (A_R1_SENSOR_LINK_HANDSHAKE && A_R2_LINK_IDS_ORDER &&
     A_R3_IDS_RECOVERY_ORDER && A_R4_IDS_PLC_ORDER &&
     A_R5_MONITOR_PUMP_OFF_HANDSHAKE)

A[] (A_C4_THREE_CLEAN_RECOVERY imply REQUIRED_CLEAN_SAMPLES == 3)
A[] (A_C5_PUMP_INTERLOCK imply (control_inhibit imply !pump_on))
A[] (A_R5_MONITOR_PUMP_OFF_HANDSHAKE imply (control_inhibit imply !pump_on))
