import pika
import json

def publish_message(message: dict):
    connection = pika.BlockingConnection(
        pika.ConnectionParameters(host='localhost')
    )
    channel = connection.channel()

    channel.queue_declare(queue='order_queue')

    channel.basic_publish(
        exchange='',
        routing_key='order_queue',
        body=json.dumps(message)
    )

    connection.close()