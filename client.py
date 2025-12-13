import socket

HEADER = 64
PORT = 8000
FORMAT = 'utf-8'
DISCONNECT_MESSAGE = "!DISCONNECT"
SERVER = "192.168.0.167"
ADDR = (SERVER, PORT)

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
# Pass the (host, port) tuple directly. Using (ADDR) would create a single-element tuple
# and is incorrect for socket.connect.
client.connect(ADDR)

def send(msg):
    message = msg.encode(FORMAT) #encodes string into a byte-object
    msg_length = len(message)
    send_length = str(msg_length).encode(FORMAT) #encode length of message
    send_length += b' ' * (HEADER - len(send_length)) #pad the length to be HEADER size
    client.send(send_length) #send the length of the message first
    client.send(message) #send the actual message
    client.recv(2048)  # wait for server response

send("Hello world")
input("Press Enter to continue...")

send(DISCONNECT_MESSAGE)