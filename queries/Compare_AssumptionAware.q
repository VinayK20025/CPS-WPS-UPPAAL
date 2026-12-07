// AA1: Tank level safety
A[] tank_level >= 0 && tank_level <= 100

// AA2: Pump activation
E<> pump_on

// AA3: Attack reachability
E<> attack_success

// AA4: Attack and pump operation coexist
E<> (attack_success && pump_on)

// AA5: Overflow reachability
E<> tank_overflow

// AA6: Overflow safety
A[] !tank_overflow

// AA7: Pump interlock
A[] (control_inhibit imply !pump_on)

// AA8: Recovery completion
E<> recovery_complete

// AA9: Deadlock freedom
A[] not deadlock