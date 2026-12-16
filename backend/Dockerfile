FROM python:3.12-slim

WORKDIR /app

COPY src ./src

RUN pip install fastapi uvicorn sqlalchemy psycopg2-binary pydantic-settings python-dotenv

ENV PYTHONPATH=/app/src

CMD ["python", "-m", "user_backend"]