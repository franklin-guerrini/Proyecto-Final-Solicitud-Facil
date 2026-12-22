FROM python:3.13-slim
WORKDIR /app
COPY requirements.lock .
RUN pip install --no-cache-dir --only-binary :all: --require-hashes -r requirements.lock && pip uninstall -y pip
COPY app.py .
COPY templates ./templates
COPY static ./static
RUN useradd --create-home appuser && mkdir instance logs && chown appuser instance logs
USER appuser
EXPOSE 10000
CMD ["sh", "-c", "exec gunicorn --workers 1 --bind 0.0.0.0:${PORT:-10000} 'app:create_app()'"]
