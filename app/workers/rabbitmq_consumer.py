 
import pika
import json

def callback(ch, method, properties, body):
    data = json.loads(body)

    print(f"Processing order: {data['order_id']}")

    # simulate email / shipping
    print("Order processed & email sent ✅")


def start_worker():
    connection = pika.BlockingConnection(
        pika.ConnectionParameters(host='localhost')
    )
    channel = connection.channel()

    channel.queue_declare(queue='order_queue')

    channel.basic_consume(
        queue='order_queue',
        on_message_callback=callback,
        auto_ack=True
    )

    print("Worker started 🚀")
    channel.start_consuming()


if __name__ == "__main__":
    start_worker()