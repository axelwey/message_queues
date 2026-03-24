import pika
import time

connection = pika.BlockingConnection(
    pika.ConnectionParameters(host='rabbitmq')
)
channel = connection.channel()

# durable=True: ook de sender declareert de queue als duurzaam
channel.queue_declare(queue='task_queue', durable=True)

# Stuur meerdere berichten met verschillende "zwaarte"
# De punten simuleren de werktijd (elk punt = 1 seconde)
taken = [
    "Taak 1.",         # 1 seconde
    "Taak 2...",       # 3 seconden
    "Taak 3.",         # 1 seconde
    "Taak 4....",      # 4 seconden
    "Taak 5..",        # 2 seconden
    "Taak 6.",         # 1 seconde
]

for taak in taken:
    channel.basic_publish(
        exchange='',
        routing_key='task_queue',
        body=taak,
        properties=pika.BasicProperties(
            # delivery_mode=2: bericht wordt opgeslagen op schijf (persistent)
            # Zonder dit: bericht leeft alleen in geheugen en gaat verloren bij crash
            delivery_mode=pika.DeliveryMode.Persistent
        )
    )
    print(f" [x] Verstuurd: {taak!r}", flush=True)
    time.sleep(0.5)  # Kleine pauze tussen berichten

connection.close()
print(" [x] Alle taken verstuurd", flush=True)
