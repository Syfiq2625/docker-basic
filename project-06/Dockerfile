FROM python:3.12-slim

ARG UID=1001
ARG GID=1001

RUN addgroup --gid ${GID} --system appgroup && \
  adduser --uid ${UID} --gid ${GID} --system --no-create-home appuser  

WORKDIR /app

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY --chown=${UID}:${GID} . .

USER appuser

EXPOSE 8080

HEALTHCHECK --interval=20s --timeout=5s --start-period=10s --retries=3 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8080/health', timeout=3)" || exit 1

CMD ["gunicorn", "--bind", "0.0.0.0:8080", "app.main:app"]
