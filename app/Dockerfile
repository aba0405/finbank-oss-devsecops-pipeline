# FLAW 4: old base image with known CVEs — Trivy image scan should catch this
FROM python:3.9-slim-bullseye

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .

# FLAW 5: running as root — Trivy config / Checkov should flag this
EXPOSE 8000
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]