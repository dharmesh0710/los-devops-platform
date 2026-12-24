FROM python:3.11-slim AS builder
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

FROM python:3.11-slim
WORKDIR /app
RUN useradd -m losuser
COPY --from=builder /install /usr/local
COPY ./src ./src
USER losuser
EXPOSE 5000
CMD ["python", "src/app.py"]