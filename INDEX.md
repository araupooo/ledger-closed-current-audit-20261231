# Index
| Case | Claim | Log |
|---|---|---|
| closed_index_hash | closed hash | logs/run.log:2 |
| current_greater | current > closed | logs/run.log:3 |
| monotonic | indices increase | logs/run.log:4 |
| hash_format | 64 hex | logs/run.log:5 |
| stale_rejected | stale rejected | logs/run.log:6 |
| gap_detection | gap flagged | logs/run.log:7 |
ALL_CHECKS_PASSED logs/run.log:8 Rerun python3 check_ledger.py; sha256sum -c MANIFEST.sha256
