FROM python:3.12-slim

WORKDIR /app

COPY . .

RUN pip install --no-cache-dir -r requirements.txt

EXPOSE 9502

CMD ["uvicorn", "RountingHistory:app", "--app-dir", "/app/src", "--host", "0.0.0.0", "--port", "9502"]
