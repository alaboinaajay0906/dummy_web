# Use Python base image
FROM python:3.10-slim

# Set workdir
WORKDIR /app

# Copy files
COPY requirements.txt requirements.txt
RUN pip install --no-cache-dir -r requiremenmts.txt

COPY . .

# Gunicorn command
CMD ["gunicorn", "-b", "0.0.0.0:5000", "app:app"]
