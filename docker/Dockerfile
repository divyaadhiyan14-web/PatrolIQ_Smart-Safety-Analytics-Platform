# Multi-stage Docker build for PatrolIQ

# Stage 1: Base image
FROM python:3.10-slim as base

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    curl \
    git \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements
COPY requirements.txt .
COPY streamlit_app/requirements.txt streamlit_requirements.txt

# Stage 2: Dependencies
FROM base as dependencies

RUN pip install --no-cache-dir -r requirements.txt && \
    pip install --no-cache-dir -r streamlit_requirements.txt

# Stage 3: Final image
FROM dependencies as final

WORKDIR /app

# Copy project files
COPY . .

# Set environment variables
ENV PYTHONUNBUFFERED=1
ENV STREAMLIT_SERVER_PORT=8501
ENV STREAMLIT_SERVER_ADDRESS=0.0.0.0

# Expose ports
EXPOSE 8501 5000

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8501/_stcore/health || exit 1

# Run Streamlit app
CMD ["streamlit", "run", "streamlit_app/app.py", "--logger.level=info"]
