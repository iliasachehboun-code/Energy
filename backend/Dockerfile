FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install system dependencies (add git here)
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    curl \
    git \
 && rm -rf /var/lib/apt/lists/*

# Copy dependency list
COPY requirements.txt .

# Install dependencies
RUN pip install --upgrade pip
RUN pip install --no-cache-dir -r requirements.txt

# Copy source code
COPY . .

# Expose the FastAPI port
EXPOSE 8000

# Run the backend
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
