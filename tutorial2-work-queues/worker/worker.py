import pika
import time

connection = pika.BlockingConnection(
    pika.ConnectionParameters(host='rabbitmq')
)
channel = connection.channel()

# durable=True: de queue overleeft een RabbitMQ herstart
# Zonder dit gaan alle berichten verloren bij een crash
channel.queue_declare(queue='task_queue', durable=True)

def callback(ch, method, properties, body):
    message = body.decode()
    print(f" [x] Ontvangen: {message!r}", flush=True)
    
    # Simuleer werk: het aantal punten in het bericht bepaalt hoe lang het duurt
    # "Hello..." duurt 3 seconden, "Hello." duurt 1 seconde
    duration = message.count('.')
    time.sleep(duration)
    
    print(f" [x] Klaar (duurde {duration}s)", flush=True)
    
    # Manual acknowledgement: vertel RabbitMQ dat het bericht verwerkt is
    # ZONDER ack: als de worker crasht, gaat het bericht verloren
    # MET ack: als de worker crasht VOOR de ack, stuurt RabbitMQ het opnieuw
    ch.basic_ack(delivery_tag=method.delivery_tag)

# Fair dispatch: stuur maximaal 1 onverwerkt bericht tegelijk naar deze worker
# Zonder dit zou RabbitMQ naïef round-robin doen,
# ook als worker 1 al 10 berichten heeft en worker 2 niets
channel.basic_qos(prefetch_count=1)

channel.basic_consume(
    queue='task_queue',
    on_message_callback=callback
    # auto_ack=False (standaard): wij sturen de ack zelf in de callback
)

print(' [*] Wacht op taken. Druk CTRL+C om te stoppen', flush=True)
channel.start_consuming()
