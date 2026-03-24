import pika
import time

connection = pika.BlockingConnection(
    pika.ConnectionParameters(host='rabbitmq')
)
channel = connection.channel()

# Declareer de fanout exchange
# Als de exchange al bestaat, doet dit niets (idempotent)
channel.exchange_declare(exchange='logs', exchange_type='fanout')

# Stuur meerdere log berichten
log_berichten = [
    "INFO: Applicatie gestart",
    "DEBUG: Verbinding gemaakt met database",
    "WARNING: Geheugengebruik boven 80%",
    "INFO: Verzoek verwerkt in 42ms",
    "ERROR: Timeout bij externe API",
]

for bericht in log_berichten:
    channel.basic_publish(
        exchange='logs',  # Stuur naar de exchange, NIET naar een queue direct
        routing_key='',   # Fanout negeert routing_key, maar het veld is verplicht
        body=bericht
    )
    print(f" [x] Verstuurd: {bericht!r}", flush=True)
    time.sleep(1)  # 1 seconde tussen berichten voor leesbaarheid

connection.close()
print(" [x] Alle logs verstuurd", flush=True)
