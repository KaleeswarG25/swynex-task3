# syntax=docker/dockerfile:1.7
# Non-root container for Task 03 - Containerize demo (SYNTHETIC data only)
FROM python:3.11-slim AS base

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    APP_HOME=/app \
    INPUT_FILE=/app/mock-input.json \
    OUTPUT_FILE=/tmp/working-data.json \
    APP_UID=10001 \
    APP_GID=10001

RUN groupadd --gid ${APP_GID} appuser \
 && useradd  --uid ${APP_UID} --gid ${APP_GID} --no-create-home --shell /usr/sbin/nologin appuser \
 && mkdir -p ${APP_HOME} /tmp \
 && chown -R ${APP_UID}:${APP_GID} ${APP_HOME} /tmp

WORKDIR ${APP_HOME}

COPY --chown=root:root run.py practice-data.csv mock-input.json /app/

USER ${APP_UID}:${APP_GID}

HEALTHCHECK --interval=30s --timeout=5s --start-period=5s --retries=3 \
  CMD python -c "import os,sys; sys.exit(0 if os.path.exists(os.environ.get('INPUT_FILE','/app/mock-input.json')) else 1)"

ENTRYPOINT ["python", "/app/run.py"]