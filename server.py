import socket
import threading

PORT =  8000
SERVER = "192.168.0.167" #ipv4 address of my computer
print(str(SERVER)) #outputs 192.168.0.167

SERVER2 = socket.gethostbyname(socket.gethostname())
print(SERVER2) #outputs 127.0.0.1

server = socket.socket()