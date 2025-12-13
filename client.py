import socket

HEADER = 64
PORT = 8000
FORMAT = 'utf-8'
DISCONNECT_MESSAGE = "!DISCONNECT"
SERVER = "192.168.0.167"
ADDR = (SERVER, PORT)

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
# Fixed: `client.connect` expects a (host, port) tuple. `ADDR` already is that tuple,
# so pass `ADDR` directly rather than `(ADDR)` which would pass a 1-tuple containing the tuple.
client.connect(ADDR)