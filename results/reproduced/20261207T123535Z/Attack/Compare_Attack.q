// A1: Tank level safety
A[] tank_level >= 0 && tank_level <= 100

// A2: Pump activation
E<> pump_on

// A3: Attack reachability
E<> attack_success

// A4: Attack and pump operation coexist
E<> (attack_success && pump_on)

// A5: Overflow reachability
E<> tank_overflow

// A6: Overflow safety
A[] !tank_overflow

// A9: Deadlock freedom
A[] not deadlock