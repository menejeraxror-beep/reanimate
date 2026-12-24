FROM python:3.12-slim
ENV TZ=Asia/Tashkent PYTHONUNBUFFERED=1
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY hisob ./hisob
CMD ["python", "-m", "hisob", "/app/data/config.json"]
