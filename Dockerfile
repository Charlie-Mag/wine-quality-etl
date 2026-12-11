FROM python:3.14-slim

WORKDIR /app

COPY pipeline.py .
COPY Data/ Data/
COPY tests/ tests/

CMD ["python3", "pipeline.py"] 