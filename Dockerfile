# Use official Python image
FROM python:3.10-slim

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Set working directory
WORKDIR /app

# Copy project files
COPY Backend /app/Backend
COPY FrontEnd /app/FrontEnd

# Install dependencies
RUN pip install --upgrade pip && \
    pip install -r /app/Backend/requirements.txt && \
    pip install -r /app/FrontEnd/requirements.txt

# Expose port
EXPOSE 5000

# Set entry point
CMD ["python", "/app/FrontEnd/app.py"]
