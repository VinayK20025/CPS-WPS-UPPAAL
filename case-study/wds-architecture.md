# WDS case-study architecture

## Scope
A bounded water distribution system (WDS) demonstrates the metamodel, assumption rules, timed-automata mapping, and traceability. It does not establish generality across every CPS domain.

## Candidate elements
| Element | Role | Modeling concern |
|---|---|---|
| Tank/process | Physical process | Water level and process dynamics |
| Sensor | Observes process state | Sampling, freshness, integrity |
| PLC/controller | Supervisory control | Command authorization and interlocks |
| Pump | Actuator | On/off state and command execution |
| Communication relationship | Connects endpoints | Delay, loss, freshness, integrity |
| Attacker | Adversarial actions | Explicit capabilities and attack surface |
| IDS/defence | Detects suspicious events | Detection semantics and stale/late observations |
| Response/interlock | Enforces safe restriction | Latching and command inhibition |
| Recovery monitor | Qualifies safe return | Consecutive clean observations and reset |

## Scenario phases
Normal operation → adversary activity/manipulated observation → detection and response → control inhibition → recovery qualification → re-enablement.

Document the physical abstraction, sampling/communication timing, attacker powers, IDS behaviour, actuator response, and recovery policy. Record each assumption in assumptions.csv with scope kind and target. State what physical and cyber processes are abstracted away.
