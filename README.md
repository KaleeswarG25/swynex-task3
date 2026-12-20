# Containerize Demo - Task 03 (DevOps Internship, Swynex Technologies)

> ALL DATA IS SYNTHETIC - fictional practice case. No real records, no credentials.

## Purpose
Create a **non-root container** with **environment configuration** for the
simulated delivery pipeline, with three documented validation cases.

## Deliverables
| File | Role |
|---|---|
| Dockerfile | Non-root container (USER 10001:10001), pinned base, HEALTHCHECK |
| docker-compose.yml | Non-root run, read-only rootfs, tmpfs /tmp, env config |
| .env.example | Environment configuration template (no secrets) |
| .dockerignore | Excludes .git, logs, local secrets |
| run.py | Container entrypoint (reads INPUT_FILE, writes OUTPUT_FILE) |
| practice-data.csv | 24 records, 5 fields (original input, unchanged) |
| mock-input.json | Working copy (JSON, same 24 records) |
| working-data.json | Output with validation_flags |
| validation-template.csv | Filled test log (T01-T03) |
| validation-log.txt | Observed output |

## Tools
- Docker / Docker Compose
- Python 3.11-slim base image (pinned)
- Git (branch workflow `feature -> develop -> release -> main`)

## Non-root design
- `RUN groupadd/useradd` creates `appuser` with UID/GID 10001
- `USER ${APP_UID}:${APP_GID}` drops privileges before ENTRYPOINT
- compose enforces `user: "10001:10001"` and `read_only: true`
- Only `/tmp` is writable via tmpfs; app files are root-owned, world-readable

## Environment configuration
| Variable | Default | Meaning |
|---|---|---|
| INPUT_FILE | /app/mock-input.json | Input path inside container |
| OUTPUT_FILE | /tmp/working-data.json | Output path (writable tmpfs) |
| APP_UID / APP_GID | 10001 / 10001 | Non-root identity |
| PYTHONUNBUFFERED | 1 | Log streaming |

## Validation cases (see validation-template.csv)
- T01 Normal -> exit 0, 24 records, 0 flags
- T02 Empty/missing -> exit 1 (rejected)
- T03 Constraint violation -> exit 2, flags [negative_duration, unknown_stage]

## Assumptions
- stage in {received, processing, shipped, complete}; status in {open, pending, closed}.
- duration_seconds non-negative integer; run_id unique text.
- Empty/missing values are flagged, never silently replaced.

## Limitations
- Sandbox only; no production registry or cluster.
- Docker CLI optional; static config checks documented when unavailable.

## Reproducibility
    docker build -t swynex-task03-demo:local .
    docker run --rm -e INPUT_FILE=/app/mock-input.json -e OUTPUT_FILE=/tmp/out.json swynex-task03-demo:local
    docker compose up --build
    python run.py            # local fallback (no Docker)
    # See validation-log.txt for observed output.