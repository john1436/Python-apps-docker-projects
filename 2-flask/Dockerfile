# Use an official Python runtime as a parent image
FROM python:3.11-slim

# Set the working directory in the container
WORKDIR /app

# Copy the requirements file and install dependencies
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application code into the container
COPY . .

# Expose the port the app runs on (Flask default is 5000, Gunicorn often uses 8000)
EXPOSE 8000

# Command to run the application using the Flask development server
CMD ["gunicorn", "-b", "0.0.0.0:8000", "app:app"]

