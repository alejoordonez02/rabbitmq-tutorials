import sys
import time

from pika.adapters.blocking_connection import BlockingChannel

from . import EXCHANGE_NAME, setup


def main():
    conn, chan = setup()

    # `exclusive=True` makes it so that the queue is deleted once the consumer is
    # closed.
    result = chan.queue_declare(queue="", exclusive=True)
    queue_name = result.method.queue

    # bind the exchange to the newly created queue, that is, tell it to send messages
    # to our queue.
    chan.queue_bind(exchange=EXCHANGE_NAME, queue=queue_name)
    print(" [*] Waiting for logs")

    def callback(ch: BlockingChannel, method, properties, body):
        print(f" [x] {body.decode()}")

    chan.basic_consume(queue=queue_name, on_message_callback=callback, auto_ack=True)
    chan.start_consuming()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("Interrupted")
        sys.exit(0)
