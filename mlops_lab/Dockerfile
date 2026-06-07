# 1. Grab a lightweight Linux computer with Python pre-installed
FROM python:3.10-slim

# 2. Set our working directory inside this virtual computer
WORKDIR /app

# 3. Copy our files from our actual PC into the virtual computer
COPY requirements.txt .
COPY main.py .

# 4. Install dependencies inside the container
RUN pip install -r requirements.txt

# 5. Tell the container to start the server when it wakes up
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]