FROM python:3.9-slim

WORKDIR /app

# Copy requirements first for better layer caching
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files (make sure model.pkl exists in the folder)
COPY . /app

EXPOSE 8000

CMD ["python", "app.py"]
