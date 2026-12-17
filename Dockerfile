FROM python:3.12-slim
WORKDIR /srv
COPY app ./app
USER nobody
EXPOSE 8001
CMD ["python3","-m","app.main"]
