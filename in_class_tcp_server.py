import socket as s

serverPort = 12503
serverIP = '127.0.0.1'

serverSocket = s.socket(s.AF_INET, s.SOCK_STREAM)
serverSocket.bind((serverIP, serverPort))
serverSocket.listen(1)
connection, adress = serverSocket.accept()

try:
    while True:
        sendMessage = input("another one")
        connection.send(sendMessage.encode)
        message = connection.recv(2048)
        print(message.decode())
finally:
    serverSocket.close()