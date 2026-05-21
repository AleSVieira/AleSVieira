FROM python:3.12-slim

WORKDIR /app

COPY simulado-historia/ /app/
COPY 7serie/materia/historia/ /app/historia/

ENV PORT=8080
EXPOSE 8080

CMD ["python", "app.py"]
