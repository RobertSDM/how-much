FROM python:3.12-alpine

WORKDIR /server

COPY ./requirements.txt .
RUN pip install -r requirements.txt
COPY . .

EXPOSE 8080
CMD ["python", "-m", "fastapi", "dev", "./app/server.py", "--reload", "--host", "0.0.0.0", "--port", "8080"]
