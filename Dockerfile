FROM python:3.14-alpine

WORKDIR /code/

ENV PYTHONPATH=/app

COPY ./requirements.txt ./alembic.ini ./entrypoint.sh  /code/

RUN pip install --no-cache-dir -r requirements.txt

COPY ./migrations /code/migrations

COPY ./app /code/app

ENTRYPOINT ["./entrypoint.sh"]

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--workers", "4"]
