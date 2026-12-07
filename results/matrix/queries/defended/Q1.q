// Q1 model-specialized query
A[] tank_level >= 0 && tank_level <= 100
A[] (control_inhibit imply !pump_on)
E<> pump_on
