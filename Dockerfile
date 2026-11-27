FROM python:3.14-slim
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/
ARG UID=1001 GID=1001
ENV UV_PROJECT_ENVIRONMENT=/venv UV_CACHE_DIR=/cache UV_LINK_MODE=copy PATH=/venv/bin:$PATH
RUN groupadd -g $GID dev && useradd -m -u $UID -g $GID dev \
 && mkdir /venv /cache /work && chown dev:dev /venv /cache /work
USER dev
WORKDIR /work
COPY --chown=dev:dev pyproject.toml uv.lock ./
RUN uv sync --frozen --no-install-project
VOLUME ["/venv", "/cache"]
CMD ["bash"]
