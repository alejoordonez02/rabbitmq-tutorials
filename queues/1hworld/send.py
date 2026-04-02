from pika import BlockingConnection, ConnectionParameters
from pika.adapters.blocking_connection import BlockingChannel

from . import QUEUE_NAME, setup

conn, chan = setup()

# cannot send a message directly to the queue, messages are sent trough an exchange
chan.basic_publish(exchange="", routing_key=QUEUE_NAME, body="Hello world!")
print(" [x] Sent 'Hello World!'")

# flush network buffers by closing the connection
conn.close()
