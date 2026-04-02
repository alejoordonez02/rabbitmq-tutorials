from pika import BlockingConnection, ConnectionParameters
from pika.adapters.blocking_connection import BlockingChannel

EXCHANGE_NAME = "topic_logs"
SEVERITIES = ["info", "warning", "error"]

BROKER_IP = "localhost"


def setup() -> tuple[BlockingConnection, BlockingChannel]:
    conn = BlockingConnection(ConnectionParameters(BROKER_IP))
    chan: BlockingChannel = conn.channel()

    chan.exchange_declare(exchange=EXCHANGE_NAME, exchange_type="topic")

    return conn, chan
