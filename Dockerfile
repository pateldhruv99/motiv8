# Use lightweight Python base image
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy project files
COPY . .

# Expose the app port
EXPOSE 5000

# Start the Flask app via Gunicorn
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app"]
