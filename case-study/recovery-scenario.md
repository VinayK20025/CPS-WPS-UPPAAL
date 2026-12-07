# WDS recovery qualification scenario

## Intended policy
The recovery monitor requires **three consecutive clean, fresh, non-injected IDS observations** before clearing a latched control inhibit.

- A clean, fresh, non-injected observation increments the qualification count.
- Any unclean, stale, or injected observation resets the count to zero.
- While inhibition is active, the pump remains off and no pending pump-on command may execute.
- The third consecutive qualifying observation completes recovery and clears inhibition, subject to the explicitly modeled re-enablement policy.

The model must state whether a third sample clears the inhibit immediately or sets a completion state consumed by the controller in a subsequent synchronized transition. Do not leave ordering implicit.

## Required handshake
1. IDS assigns the current observation's clean/fresh/injected values.
2. IDS emits `ids_sample!`.
3. RecoveryMonitor receives `ids_sample?`.
4. The monitor evaluates the assigned observation values.
5. A qualifying sample increments the count; a disqualifying sample resets it.
6. The third qualifying sample sets recovery completion and triggers the documented inhibit-clear protocol.

Specify variable ownership; no other automaton should write IDS observation variables between assignment and monitor evaluation.

## Cases to address
Missing/delayed samples; duplicated/reordered samples if permitted; stale observations; injected/unclean observations; IDS restart; monitor/controller restart and counter initialization; pending pump-on command when inhibition is latched; behaviour after recovery completion.

## Safety and liveness intent
Safety: inhibition prevents pump activation, including execution of already pending commands. Liveness: recovery completion is reachable when the environment supplies at least three consecutive qualifying observations and all other stated enabling conditions hold. This is conditional; an environment that withholds observations indefinitely defeats unconditional liveness.

This scenario specification is not an executable model or verification result.
