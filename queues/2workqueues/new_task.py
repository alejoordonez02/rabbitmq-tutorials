import sys

from pika import BasicProperties, DeliveryMode

from . import QUEUE_NAME, setup

conn, chan = setup()

msg = " ".join(sys.argv[1:]) or "Hello World!"
chan.basic_publish(
    exchange="",
    routing_key=QUEUE_NAME,
    body=msg,
    properties=BasicProperties(delivery_mode=DeliveryMode.Persistent),
)

print(f" [x] Sent {msg}")

conn.close()
