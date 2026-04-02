import sys

from . import EXCHANGE_NAME, setup

conn, chan = setup()

msg = " ".join(sys.argv[1:]) or "Hello World!"
# Before we were letting exchange be the default one.
chan.basic_publish(exchange=EXCHANGE_NAME, routing_key="", body=msg)

print(f" [x] Sent {msg}")

conn.close()
