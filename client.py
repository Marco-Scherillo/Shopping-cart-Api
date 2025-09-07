import socket

serverIP = "10.196.84.102"
serverPort = 12500

clientSocket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
try:
    while True:
        message = input("I like birds")
        clientSocket.sendto(message.encode(), (serverIP , serverPort))
finally:
    clientSocket.close()

