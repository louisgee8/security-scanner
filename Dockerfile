# syntax=docker/dockerfile:1
# ^ Enables BuildKit features like cache mounts (the pip cache below).

# --- Base image -------------------------------------------------------------
# slim = Debian with just enough to run Python. Small attack surface, fast pulls.
# Pinned to 3.12 (not :latest) so builds are reproducible.
FROM python:3.12-slim

# --- Runtime environment ----------------------------------------------------
# PYTHONDONTWRITEBYTECODE: skip .pyc files (no benefit in an ephemeral container).
# PYTHONUNBUFFERED: stream stdout/stderr immediately so `docker logs` is live.
# PIP_DISABLE_PIP_VERSION_CHECK: drop the noisy "new pip available" line.
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

# --- Non-root user ----------------------------------------------------------
# Containers run as root by default. Create an unprivileged user so a process
# escape can't act as root inside the container. The app never needs root.
RUN useradd --create-home --uid 1000 scanner

WORKDIR /app

# --- Dependencies + package -------------------------------------------------
# Copy build metadata and source, then install. The pip cache mount keeps
# downloaded wheels between builds, so even when this layer rebuilds after a
# code edit, pip skips re-downloading the dependency tree.
COPY pyproject.toml README.md ./
COPY src ./src
RUN --mount=type=cache,target=/root/.cache/pip \
    pip install .

# --- Drop privileges --------------------------------------------------------
# Everything from here runs as the unprivileged user.
USER scanner

# --- Entry point ------------------------------------------------------------
# The console script installed by pyproject ([project.scripts]).
# Typer collapses the single command, so pass just the file at run time:
#   docker run --rm -e GOOGLE_API_KEY -v "$PWD":/code IMAGE /code/vulnerable.py
ENTRYPOINT ["security-scanner"]
