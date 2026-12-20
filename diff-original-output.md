# Original-to-Output Workflow (Synthetic Data)

Original input : practice-data.csv   (24 records, 5 fields - UNCHANGED)
Working copy   : mock-input.json     (same 24 records, JSON format)
Container entry: run.py (reads INPUT_FILE, writes OUTPUT_FILE)
Output         : working-data.json   (validated + validation_flags)

## Container design
- Non-root user: UID/GID 10001:10001
- Environment config: INPUT_FILE, OUTPUT_FILE, APP_UID, APP_GID
- Read-only root filesystem + tmpfs /tmp in compose
- HEALTHCHECK verifies input file presence

No original value was altered, replaced, or dropped.