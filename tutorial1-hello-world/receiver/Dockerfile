FROM python:3

# Installeer pika: de Python AMQP-client voor RabbitMQ
RUN pip install pika

# Kopieer de Python-bestanden naar de container
COPY . .

# Standaard startcommando (kan overschreven worden in docker-compose)
CMD ["python", "-u", "receive.py"]
