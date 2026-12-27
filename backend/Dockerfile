FROM python:3.12-slim

WORKDIR /app
COPY backend/requirements.txt /app/backend/requirements.txt
RUN pip install --no-cache-dir -r /app/backend/requirements.txt

COPY student.py /app/student.py
COPY backend /app/backend
COPY backend/docker-entrypoint.sh /app/backend/docker-entrypoint.sh
RUN chmod +x /app/backend/docker-entrypoint.sh

WORKDIR /app/backend
ENV PYTHONPATH=/app/backend:/app
EXPOSE 8000
ENTRYPOINT ["/app/backend/docker-entrypoint.sh"]
