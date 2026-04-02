from pika import BlockingConnection, ConnectionParameters
from pika.adapters.blocking_connection import BlockingChannel

EXCHANGE_NAME = "task_queue"

BROKER_IP = "localhost"


def setup() -> tuple[BlockingConnection, BlockingChannel]:
    conn = BlockingConnection(ConnectionParameters(BROKER_IP))
    chan: BlockingChannel = conn.channel()

    # The producer doesn't actually send messages directly to a queue,
    # instead, it sends them to an exchange, which will in turn deliver
    # them to some queues according to some policy. By default, RabbitMQ
    # uses the default exchange, identified by the emtpy string `""`.
    # `fanout` broadcast messages to all queues it knows
    chan.exchange_declare(exchange=EXCHANGE_NAME, exchange_type="fanout")

    return conn, chan
