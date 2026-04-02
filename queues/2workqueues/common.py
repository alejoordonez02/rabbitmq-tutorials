from pika import BlockingConnection, ConnectionParameters
from pika.adapters.blocking_connection import BlockingChannel

QUEUE_NAME = "task_queue"

BROKER_IP = "localhost"


def setup() -> tuple[BlockingConnection, BlockingChannel]:
    conn = BlockingConnection(ConnectionParameters(BROKER_IP))
    chan: BlockingChannel = conn.channel()

    # durable=True makes it so the queue will survive a rabbitmq node restart.
    # Of course there is a duration of time in which a message will be lost,
    # that is, between it's received and it's persisted. Also RabbitMQ wont be
    # calling `fsync(2)` for every message. "Publisher confirms" offers more
    # persistence guarantees.
    chan.queue_declare(
        queue=QUEUE_NAME, durable=True, arguments={"x-queue-type": "quorum"}
    )

    return conn, chan
