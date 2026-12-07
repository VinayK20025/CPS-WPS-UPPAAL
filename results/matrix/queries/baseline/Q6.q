// Q6 model-specialized query
A[] tank_level >= 0 && tank_level <= 100
A[] (pump_on imply tank_level >= 0)
