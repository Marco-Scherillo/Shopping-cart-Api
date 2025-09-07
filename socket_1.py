import socket

serverIP = "127.0.0.1"
serverPort = 1450

serverSocket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
serverSocket.bind((serverIP, serverPort))

try:
    while True:
        message, adress = serverSocket.recvfrom()
        print(message.decode(), adress)
finally:
    serverSocket.close()
    print("Socket closed")