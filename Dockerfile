FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py gunicorn_config.py ./
EXPOSE 8000
CMD ["gunicorn", "-c", "gunicorn_config.py", "app:app"]
