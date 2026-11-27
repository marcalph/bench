FROM python:3.14-slim
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/
ENV UV_PROJECT_ENVIRONMENT=/venv UV_CACHE_DIR=/cache UV_LINK_MODE=copy PATH=/venv/bin:$PATH
WORKDIR /work
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-install-project
VOLUME ["/venv", "/cache"]
CMD ["bash"]
