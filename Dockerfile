FROM python:3.12-slim

WORKDIR /app

# Install application dependencies
COPY app/requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# Copy application source code
COPY app/ .

# Create and use a non-root user
RUN useradd --create-home appuser

USER appuser

EXPOSE 5000

# Run Flask application using Gunicorn
CMD ["gunicorn", "--workers", "1", "--bind", "0.0.0.0:5000", "--access-logfile", "-", "app:app"]
