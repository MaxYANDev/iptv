FROM python:3.11-alpine

# 安装依赖
RUN pip install --no-cache-dir flask requests

# 复制 app
COPY . /app
WORKDIR /app

EXPOSE 8080

CMD ["python3", "app.py"]