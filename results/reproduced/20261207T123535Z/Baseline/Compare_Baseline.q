// P1: Tank level safety
A[] tank_level >= 0 && tank_level <= 100

// P2: Pump activation reachability
E<> pump_on

// P3: Deadlock freedom
A[] not deadlock