// Q3 — Security behaviour
// Attack reachability and attack/defence interaction.

E<> attack_success
E<> sample_injected
E<> (attack_success && control_inhibit)
E<> (attack_success && !pump_on)
A[] (sample_injected imply attack_success)
