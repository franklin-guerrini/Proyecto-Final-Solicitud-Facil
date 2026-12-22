FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py .
COPY templates ./templates
COPY static ./static
RUN useradd --system --uid 10001 app && mkdir instance logs && chown app instance logs
USER app
EXPOSE 10000
CMD ["sh", "-c", "exec gunicorn --workers 1 --bind 0.0.0.0:${PORT:-10000} 'app:create_app()'"]
