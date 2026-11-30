# Build dependencies are installed from the fully pinned requirements file.
FROM python:3.12-slim AS builder

ENV PYTHONDONTWRITEBYTECODE=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

WORKDIR /build
COPY requirements.txt ./
RUN python -m pip install \
    --no-cache-dir \
    --only-binary=:all: \
    -r requirements.txt

COPY pyproject.toml README.md ./
COPY src ./src
RUN groupadd --system --gid 10001 repophantom-builder \
    && useradd --system --uid 10001 \
       --gid repophantom-builder \
       --create-home \
       --home-dir /home/repophantom-builder \
       repophantom-builder \
    && mkdir -p /wheels \
    && chown -R 10001:10001 /build /wheels

USER 10001:10001
RUN python -m pip wheel \
    --no-deps \
    --no-build-isolation \
    --wheel-dir=/wheels \
    .

# Runtime stage contains only the application wheel, not the build toolchain.
FROM python:3.12-slim AS runtime

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

RUN groupadd --system --gid 10001 repophantom \
    && useradd --system --uid 10001 \
       --gid repophantom \
       --create-home \
       --home-dir /home/repophantom \
       repophantom

WORKDIR /app
COPY --from=builder /wheels /tmp/wheels
RUN python -m pip install \
    --no-cache-dir \
    --only-binary=:all: \
    --no-deps \
    /tmp/wheels/repophantom-*.whl \
    && rm -rf /tmp/wheels \
    && chown -R 10001:10001 /app

USER 10001:10001

ENTRYPOINT ["repophantom"]
CMD ["Example support request", "The application reports a timeout."]
