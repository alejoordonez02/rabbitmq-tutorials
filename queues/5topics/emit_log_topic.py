import sys

from . import EXCHANGE_NAME, SEVERITIES, setup

conn, chan = setup()

severity = sys.argv[1] if len(sys.argv) > 1 else SEVERITIES[0]  # info
msg = " ".join(sys.argv[2:]) or "Hello World!"
chan.basic_publish(exchange=EXCHANGE_NAME, routing_key=severity, body=msg)

print(f" [x] Sent {severity}:{msg}")

conn.close()
