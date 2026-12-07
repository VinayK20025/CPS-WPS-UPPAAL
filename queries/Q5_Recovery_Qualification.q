// Q5 — Recovery qualification
// The intended policy requires exactly three consecutive clean, fresh,
// non-injected observations; a disqualifying observation resets the counter.

A[] (clean_count <= REQUIRED_CLEAN_SAMPLES)
A[] (recovery_complete imply clean_count == REQUIRED_CLEAN_SAMPLES)
A[] (recovery_complete imply !control_inhibit)
E<> recovery_complete
E<> (control_inhibit && clean_count == 0)
