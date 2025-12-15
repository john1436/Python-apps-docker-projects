# ===============================
# Stage 1: Builder
# ===============================
FROM python:3.11 AS build

WORKDIR /app

COPY requirements.txt .
RUN pip install --prefix=/install -r requirements.txt


# ===============================
# Stage 2: Runtime
# ===============================
FROM python:3.11-slim

WORKDIR /app

# Create non-root user
RUN addgroup --system --gid 1000 flaskgroup && \
    adduser --system --uid 1000 --ingroup flaskgroup --shell /bin/sh flaskuser

# Copy dependencies from build stage
COPY --from=build /install /usr/local

# ✅ COPY APPLICATION CODE (THIS WAS MISSING)
COPY . .

# Switch to non-root user
USER flaskuser

EXPOSE 8000

CMD ["gunicorn", "-b", "0.0.0.0:8000", "app:app"]

