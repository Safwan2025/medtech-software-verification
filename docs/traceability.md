# Educational traceability matrix

| ID | Requirement | Verification |
|---|---|---|
| R01 | Start only from Idle | C++ R01_start |
| R02 | Frozen mode cannot acquire frames | C++ R02_freeze; QML test_frozenStopsFrames; Python test_normal |
| R03 | Fault blocks acquisition; explicit reset returns Idle | C++ R03_fault; QML test_faultRequiresReset; Python test_fault |
| R04 | Invalid transitions do not modify state | C++ R04_invalidTransitions |
| R05 | Corrupted event records rejected | Python test_corrupted_trace, test_invalid_action, test_boolean_count |

## Scope
This is an isolated educational state model, not end-to-end validation of the companion desktop application. QML and Python tests demonstrate independent models and fault injection. A future step is to connect actual app telemetry and use Squish against native UI controls. No Squish license or execution is claimed. No IEC 62304, ISO 14971 or regulatory compliance claim is made.
