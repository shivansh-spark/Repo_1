# 1. Use Python installed on a small Linux system
FROM python:3.11-slim

# 2. Set working directory inside container
WORKDIR /app

# 3. Copy your Python file
COPY  . /app

RUN pip install -r requirements.txt

# 4. Make port 80 available to the world outside this container (Optional, only for web apps)
EXPOSE 5000

# 5. Run the script
CMD ["python", "test.py"]
