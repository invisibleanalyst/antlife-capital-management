# Research log

## 2026-12-07

Phase 00 / ACM-000-001 / tasks 00.01–00.03. Recorded Duane's approval, established repo records and opened the data audit. Examined Dartmouth French factor definitions and FRED CPI metadata. No returns analysis performed. Next: sample validation and reproducible environment setup.

Phase 00 / ACM-000-001 / tasks 00.02 and 00.03. Rebuilt a clean Python 3.12 environment using pinned Jupyter dependencies. Dependency checks, notebook format and in-process kernel execution passed. Native subprocess kernel startup failed under the execution host's local socket restrictions on both TCP and IPC. Validated French and FRED samples, checked source definitions and rights, and recorded counts and hashes. Missing October 2025 CPI affects two one-month real return calculations. No performance analysis was run. Next: data architecture and separate-process Jupyter check on a socket-enabled host.
