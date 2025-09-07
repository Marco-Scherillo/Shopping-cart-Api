import socket

serverIP = '127.0.0.1'
serverPort = 12503

connection = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
connection, adress = socket.accept()
connection.connect((serverIP, serverPort))

try:
    while True:
        sendMessage = input("another one")
        connection.send(sendMessage.encode)
        message = connection.recv(2048)
        print(message.decode())
finally:
    connection.close()