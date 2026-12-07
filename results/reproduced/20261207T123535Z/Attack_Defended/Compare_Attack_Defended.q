// D1: Tank level safety
A[] tank_level >= 0 && tank_level <= 100

// D2: Pump activation
E<> pump_on

// D3: Attack reachability
E<> attack_success

// D4: Attack and pump operation coexist
E<> (attack_success && pump_on)

// D5: Overflow reachability
E<> tank_overflow

// D6: Overflow safety
A[] !tank_overflow

// D7: Pump interlock
A[] (control_inhibit imply !pump_on)

// D8: Recovery completion
E<> recovery_complete

// D9: Deadlock freedom
A[] not deadlock