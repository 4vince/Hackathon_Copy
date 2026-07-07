# Packages everything for submission
FROM python:3.12-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy source
COPY config/ config/
COPY src/ src/
COPY tests/ tests/
COPY main.py .
COPY eval_harness.py .

# Default: run the router (override with --entrypoint for eval)
ENTRYPOINT ["python", "main.py"]
CMD ["--help"]
