import sys
import time

from pika.adapters.blocking_connection import BlockingChannel

from . import QUEUE_NAME, setup


def main():
    conn, chan = setup()

    def callback(ch: BlockingChannel, method, properties, body):
        print(f" [x] Received {body.decode()}")
        time.sleep(body.count(b"."))
        print(" [x] Done")
        ch.basic_ack(delivery_tag=method.delivery_tag)

    # don't dipatch a new message to a worker until it has processed and akc'd
    # the previous one. Otherwise, the default round robin fashion could be
    # unfair if for example there were two workers and all odd messages were more
    # time consuming.
    chan.basic_qos(prefetch_count=1)
    # removed auto_ack since callback is now sending a proper ack
    # after a worker terminates, all unackknowledged msgs are redelivered
    chan.basic_consume(queue=QUEUE_NAME, on_message_callback=callback)

    print(" [*] Waiting for messages")
    chan.start_consuming()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("Interrupted")
        sys.exit(0)
