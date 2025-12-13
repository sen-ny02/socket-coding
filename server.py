import socket
import threading

HEADER = 64
PORT = 8000
SERVER = "192.168.0.167"  # ipv4 address of my computer
print(str(SERVER))  # outputs 192.168.0.167
ADDR = (SERVER, PORT)
FORMAT = 'utf-8'
DISCONNECT_MESSAGE = "!DISCONNECT"

LOOPBACK = socket.gethostbyname(socket.gethostname())
print(LOOPBACK)  # outputs 127.0.0.1

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(ADDR)  # bound the socket to the address, anything that goes through that address will be handled by this socket

def handle_client(conn, addr):
    # Fixed: use an f-string so addr is interpolated correctly
    print(f"[NEW CONNECTION] {addr} connected.")

    connected = True
    while connected:
        # Protocol: first receive a fixed-size header containing the length (as text),
        # then receive the actual message of that length.
        # We decode the header and try to parse the integer length.
        msg_length_raw = conn.recv(HEADER).decode(FORMAT)
        if msg_length_raw:
            try:
                msg_length = int(msg_length_raw)
            except ValueError:
                # If parsing fails, print and break — client didn't follow the protocol
                print(f"[ERROR] invalid message length from {addr}: {msg_length_raw!r}")
                break

            # Fixed typo: `recev` -> `recv`. Receive the message body of length `msg_length`.
            msg = conn.recv(msg_length).decode(FORMAT)
            if msg == DISCONNECT_MESSAGE:
                connected = False

            print(f"[{addr}] {msg}")

    conn.close()

def start():
    server.listen()
    print(f"[LISTENING] server is listening on {SERVER}")
    while True:
        conn, addr = server.accept()
        thread = threading.Thread(target=handle_client, args=(conn, addr))
        thread.start()
        print(f"[ACTIVE CONNECTIONS] {threading.active_count() - 1}")

print("[STARTING] server is starting...")
start()

