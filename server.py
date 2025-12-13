import socket
import threading

PORT =  8000
SERVER = "192.168.0.167" #ipv4 address of my computer
print(str(SERVER)) #outputs 192.168.0.167
ADDR = (SERVER, PORT)

LOOPBACK = socket.gethostbyname(socket.gethostname())
print(LOOPBACK) #outputs 127.0.0.1

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
