// Q5 model-specialized query
A[] clean_count <= REQUIRED_CLEAN_SAMPLES
A[] (recovery_complete imply clean_count == REQUIRED_CLEAN_SAMPLES)
A[] (recovery_complete imply !control_inhibit)
E<> recovery_complete
