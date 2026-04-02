import sys

from pika.adapters.blocking_connection import BlockingChannel

from . import EXCHANGE_NAME, SEVERITIES, setup


def main():
    conn, chan = setup()

    result = chan.queue_declare(queue="", exclusive=True)
    queue_name = result.method.queue

    severities = sys.argv[1:] if len(sys.argv) > 1 else SEVERITIES
    for s in severities:
        chan.queue_bind(exchange=EXCHANGE_NAME, queue=queue_name, routing_key=s)

    print(" [*] Waiting for logs")

    def callback(ch: BlockingChannel, method, properties, body):
        print(f" [x] {method.routing_key}:{body.decode()}")

    chan.basic_consume(queue=queue_name, on_message_callback=callback, auto_ack=True)
    chan.start_consuming()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("Interrupted")
        sys.exit(0)
