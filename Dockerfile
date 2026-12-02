# syntax=docker/dockerfile:1
FROM python:3.12-slim AS construccion
ENV PIP_NO_CACHE_DIR=1 PIP_DISABLE_PIP_VERSION_CHECK=1
WORKDIR /src
COPY requirements.txt requirements-app.txt ./
RUN python -m venv /opt/venv && /opt/venv/bin/pip install -r requirements-app.txt

FROM python:3.12-slim AS consola
ENV PATH="/opt/venv/bin:$PATH" PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1 \
    DATABASE_URL=sqlite:////data/app.db COURSES_DIR=/cursos
RUN useradd --system --uid 10001 --home-dir /nonexistent --shell /usr/sbin/nologin app \
    && mkdir /data /cursos && chown app /data
COPY --from=construccion /opt/venv /opt/venv
WORKDIR /srv
COPY app ./app
COPY curso ./curso
COPY migrations ./migrations
COPY schemas ./schemas
COPY alembic.ini ./
USER app
VOLUME ["/data"]
EXPOSE 8000
HEALTHCHECK --interval=30s --timeout=5s --start-period=15s \
    CMD python -c "import urllib.request as u; u.urlopen('http://127.0.0.1:8000/login', timeout=3)" || exit 1
CMD ["uvicorn", "app.main:create_app", "--factory", "--host", "0.0.0.0", "--port", "8000", "--proxy-headers"]

# Claude Code, con versión fija, para el trabajador de «Preguntar a Claude» (compose.consultas.yaml)
FROM node:22-bookworm-slim AS claude
RUN npm install -g --omit=dev @anthropic-ai/claude-code@2.1.333 && npm cache clean --force

# Imagen publicada: la consola con los cursos dentro y el trabajador (docs/despliegue.md). La instalación local usa la
# etapa «consola». Los libros de estudio nunca entran: se montan en el servidor.
FROM consola AS publicada
USER root
# Claude Code es un binario nativo: no necesita Node.js en la imagen
COPY --from=claude /usr/local/lib/node_modules/@anthropic-ai/claude-code/bin/claude.exe /usr/local/bin/claude
RUN mkdir /estado && chown app /estado
COPY scripts/consultas_trabajador.py scripts/validador_scope.py scripts/journal_consultas.py /srv/trabajador/
COPY cursos /cursos
USER app
