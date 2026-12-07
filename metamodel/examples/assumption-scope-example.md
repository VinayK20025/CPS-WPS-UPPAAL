# Assumption scope example

Illustrative only; not an executable model instance.

| ID | Scope kind | Target | Statement |
|---|---|---|---|
| A-C-SENSOR-01 | component | Sensor-01 | Sensor sampling period is within its specified operating bound |
| A-R-LINK-01 | relationship | Link-Sensor-PLC | Messages preserve declared message identity on this link |

The first concerns a component property. The second constrains an interaction. The sensor may satisfy its sampling premise while the communication relationship violates its delivery premise. Machine-checkable instances must express predicates in a declared language and define timing units and bounds.
