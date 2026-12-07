# UPPAAL query locations

Paper-specific queries belong in this directory. Each query must have a stable ID, natural-language interpretation, relevant assumptions, expected state space, and evidence record. Query syntax and identifiers must be checked against the exact model declarations before execution.

## Query intents (not executable queries yet)
| ID | Property intent | Caveat |
|---|---|---|
| Q-SAFE-01 | While control inhibition is active, pump remains off | Cover every pump-on path and pending command |
| Q-SAFE-02 | No pump-on command is pending while inhibition is active | Model buffering and cancellation |
| Q-REC-01 | Recovery completion is reachable | Reachability alone is not safety |
| Q-REC-02 | Completion follows the required qualification state | Define counter saturation and exactness |
| Q-LIVE-01 | No unintended deadlock under declared assumptions | Interpret intentional terminal/committed states |
| Q-TIME-01 | Timing obligations meet declared bounds | Bounds must be specified |

These are requirements, not verified queries. Include positive and negative scenarios to avoid vacuity. Do not weaken properties merely to obtain passing outcomes.
