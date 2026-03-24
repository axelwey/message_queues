import pika

# Maak verbinding met RabbitMQ. 
# De hostnaam 'rabbitmq' is de naam van de service in docker-compose.
# Docker's interne DNS zorgt dat containers elkaar bij naam kunnen bereiken.
connection = pika.BlockingConnection(
    pika.ConnectionParameters(host='rabbitmq')
)
channel = connection.channel()

# Declareer de queue. Als de queue al bestaat, doet dit niets.
# Idempotent: veilig om meerdere keren aan te roepen.
# Zowel sender als receiver declareren de queue omdat we niet zeker weten
# wie als eerste start.
channel.queue_declare(queue='hello')

# Definieer de callback: wat moet er gebeuren als een bericht binnenkomt?
# ch = het channel, method = metadata, properties = headers, body = de inhoud
def callback(ch, method, properties, body):
    print(f" [x] Ontvangen: {body.decode()}", flush=True)
    # flush=True zorgt dat de output meteen zichtbaar is in Docker logs
    # Zonder dit kan Python output bufferen en zie je niets in de terminal

# Registreer de consumer op de queue 'hello'
# auto_ack=True: bericht wordt automatisch als "verwerkt" gemarkeerd
channel.basic_consume(
    queue='hello',
    on_message_callback=callback,
    auto_ack=True
)

print(' [*] Wacht op berichten. Druk CTRL+C om te stoppen', flush=True)

# Start de event loop: blijft continu luisteren naar nieuwe berichten
channel.start_consuming()
