FROM python:3.12-slim

WORKDIR /app

RUN addgroup --gid 1001 --system appgroup && \
  adduser --uid 1001 --gid 1001 --system --no-create-home appuser  

COPY requirements.txt .

RUN python -m pip install --upgrade pip && \
  pip install --no-cache-dir -r requirements.txt

COPY . .

RUN chown -R appuser:appgroup /app

USER appuser

HEALTHCHECK --interval=20s --timeout=5s --start-period=10s --retries=3 \
  CMD curl -f http://localhost:8080/health || exit 1

EXPOSE 8080

CMD ["gunicorn", "--bind", "0.0.0.0:8080", "app.main:app"]
