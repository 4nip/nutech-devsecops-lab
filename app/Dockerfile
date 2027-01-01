# Stage 1: Builder
FROM python:3.12-slim AS builder
WORKDIR /install
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install/packages -r requirements.txt

# Stage 2: Production (minimal image)
FROM python:3.12-alpine AS production
WORKDIR /app

COPY --from=builder /install/packages /usr/local
COPY app.py .

# Jalan bukan sebagai root (best practice keamanan)
RUN adduser -D appuser
USER appuser

EXPOSE 5000

HEALTHCHECK --interval=30s --timeout=5s --retries=3 \
  CMD wget -qO- http://localhost:5000/health || exit 1

CMD ["gunicorn", "-b", "0.0.0.0:5000", "app:app"]
