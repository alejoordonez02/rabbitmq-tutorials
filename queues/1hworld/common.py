from .common import QUEUE_NAME, setup
from pika import BlockingConnection, ConnectionParameters
from pika.adapters.blocking_connection import BlockingChannel

QUEUE_NAME = "hello"

# broker running on this machine
BROKER_IP = "localhost"


def setup() -> tuple[BlockingConnection, BlockingChannel]:
    # connect to the broker
    conn = BlockingConnection(ConnectionParameters(BROKER_IP))
    chan: BlockingChannel = conn.channel()

    # create a queue
    chan.queue_declare(
        queue=QUEUE_NAME, durable=True, arguments={"x-queue-type": "quorum"}
    )

    return conn, chan
