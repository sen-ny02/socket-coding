import socket
import threading

PORT =  8000
SERVER = "192.168.0.167" #ipv4 address of my computer
print(str(SERVER)) #outputs 192.168.0.167
ADDR = (SERVER, PORT)

LOOPBACK = socket.gethostbyname(socket.gethostname())
print(LOOPBACK) #outputs 127.0.0.1

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(ADDR) #bound the socket to the address, anything that goes through that address will be handled by this socket

def handle_client(conn, addr):
    pass

def start():
    server.listen()
    while True:
        conn, addr = server.accept() 
        thread = threading.Thread(target=handle_client, args=(conn, addr))

print("[STARTING] server is starting...")
start()

