# Use official Playwright Python image pre-configured with browser dependencies
FROM mcr.microsoft.com/playwright/python:v1.40.0-jammy

# Set working directory inside the container
WORKDIR /app

# Copy requirements file first for Docker caching
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application source code
COPY . .

# Default command to run the main tracker process
CMD ["python", "main.py"]
