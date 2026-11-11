FROM python:3.15-slim
WORKDIR /app
COPY app.py utils.py ./
CMD ["python", "-u", "app.py"]
