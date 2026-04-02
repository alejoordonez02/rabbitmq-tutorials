import sys

from pika import BlockingConnection, ConnectionParameters
from pika.adapters.blocking_connection import BlockingChannel

from . import QUEUE_NAME, setup


def main():
    conn, chan = setup()

    # define the callback function that's to be linked to the receiving event
    def callback(ch: BlockingChannel, method, properties, body):
        print(f" [x] Received {body}")

    # tell rabbit that callback should receive messages from 'hello' queue
    chan.basic_consume(queue=QUEUE_NAME, auto_ack=True, on_message_callback=callback)

    # wait for data and run callbacks never-ending loop
    print(" [*] Waiting for messages")
    chan.start_consuming()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("Interrupted")
        sys.exit(0)
