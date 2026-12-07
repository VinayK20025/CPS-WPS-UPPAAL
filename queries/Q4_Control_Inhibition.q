// Q4 — Control inhibition safety
// The inhibit latch must prevent pump operation and pump-on command execution.

A[] (control_inhibit imply !pump_on)
A[] (control_inhibit imply clean_count < REQUIRED_CLEAN_SAMPLES)
A[] (pump_on imply !control_inhibit)
E<> control_inhibit
