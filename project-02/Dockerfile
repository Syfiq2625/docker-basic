FROM python:3.11-slim

ARG UID=1001
ARG GID=1001

RUN addgroup --gid ${GID} --system appuser && \
  adduser --uid ${UID} --gid ${GID} --system --no-create-home appuser

WORKDIR /app

ENV PYTHONUNBUFFERED=1 \
  PYTHONDONTWRITEBYTECODE=1

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY --chown=${UID}:${GID} . .

USER appuser

EXPOSE 5000

CMD ["python", "app.py"]
