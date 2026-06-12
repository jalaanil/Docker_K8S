# Use a light version of Python
FROM python:3.10-slim

# Set the working directory inside the container
WORKDIR /app
COPY requirements.txt  .

# Install Flask
RUN pip install -r requirements.txt

# Copy the app code into the container

COPY app*.py .
COPY ML/serve*.py .
COPY ML/models/*.bin .

# Expose the port the app runs on
EXPOSE 5000

# Start the app
# CMD ["python", "app_flask.py"]
# CMD ["uvicorn", "app_fastapi.py"]
# CMD ["uvicorn", "app_fastapi:app", "--reload", "--host", "0.0.0.0", "--port", "5000"]
CMD ["uvicorn", "serve_simplelr:app", "--reload", "--host", "0.0.0.0", "--port", "5000"]