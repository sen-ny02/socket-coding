import socket
import threading

HEADER = 64
PORT = 8000
SERVER = "192.168.0.167"  # ipv4 address of my computer
# Use a lock to serialize prints from multiple threads so lines don't interleave
print_lock = threading.Lock()
with print_lock:
    print(str(SERVER), flush=True)  # outputs 192.168.0.167
ADDR = (SERVER, PORT)
FORMAT = 'utf-8'
DISCONNECT_MESSAGE = "!DISCONNECT"

LOOPBACK = socket.gethostbyname(socket.gethostname())
with print_lock:
    print(LOOPBACK, flush=True)  # outputs 127.0.0.1

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
# Allow immediate reuse of the address (useful during development restarts)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind(ADDR)  # bound the socket to the address, anything that goes through that address will be handled by this socket

def handle_client(conn, addr):
    # Ensure the connection message is printed atomically to avoid interleaving
    with print_lock:
        print(f"[NEW CONNECTION] {addr} connected.", flush=True)

    connected = True
    while connected:
        msg_length = conn.recv(HEADER).decode(FORMAT)  # how many bytes of data to receive at once
        if msg_length:
            msg_length = int(msg_length)
            msg = conn.recv(msg_length).decode(FORMAT)
            if msg == DISCONNECT_MESSAGE:
                connected = False
            
            with print_lock:
                print(f"[{addr}] {msg}", flush=True)
            conn.send("Msg received".encode(FORMAT))
    conn.close()

def start():
    server.listen()
    with print_lock:
        print(f"[LISTENING] server is listening on {SERVER}", flush=True)
    while True:
        conn, addr = server.accept()
        thread = threading.Thread(target=handle_client, args=(conn, addr))
        thread.start()
        # Print the active connections count atomically
        with print_lock:
            print(f"[ACTIVE CONNECTIONS] {threading.active_count() - 1}", flush=True)

with print_lock:
    print("[STARTING] server is starting...", flush=True)
start()

