# Use official light-weight Python image
FROM python:3.10-slim

# Set working directory
WORKDIR /app

# Install system dependencies if any are needed (none required for basic sklearn/flask)
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements file first to leverage Docker cache
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt gunicorn

# Copy all source files
COPY . .

# Generate dataset and train the model during the image build phase
# This ensures model.pkl is packaged inside the container
RUN python generate_dataset.py && python train.py

# Expose the Flask service port
EXPOSE 5000

# Run Flask micro-service using Gunicorn
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app"]
