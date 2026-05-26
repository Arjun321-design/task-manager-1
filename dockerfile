FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install flask flask-cors
COPY app.py .
COPY index.html .
CMD ["python", "app.py"]