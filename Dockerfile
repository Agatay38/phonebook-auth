FROM python:3.11-slim

# work directory
WORKDIR /app

# Copy requirements first (for better caching)
COPY requirements.txt /app/

# Installing dependencies
RUN pip install --upgrade pip
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY ./app /app/app
COPY ./tests /app/tests

# ВАЖНО: Adding /app to PYTHONPATH, so that pytest can find the app module
ENV PYTHONPATH=/app

# do not buffer output
ENV PYTHONUNBUFFERED=1

# Run FastAPI by commands
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]