import pika

# Verbinding maken met de RabbitMQ broker
# 'rabbitmq' = de service naam in Docker Compose
connection = pika.BlockingConnection(
    pika.ConnectionParameters(host='rabbitmq')
)
channel = connection.channel()

# Declareer de queue (zie uitleg hierboven bij receiver)
channel.queue_declare(queue='hello')

# Publiceer een bericht naar de queue
# exchange='': gebruik de default exchange (direct naar queue op naam)
# routing_key='hello': stuur naar de queue met deze naam
# body: de inhoud van het bericht (bytes of string)
channel.basic_publish(
    exchange='',
    routing_key='hello',
    body='Hello World!'
)

print(" [x] Verzonden: 'Hello World!'", flush=True)

# Sluit de verbinding netjes af
connection.close()
