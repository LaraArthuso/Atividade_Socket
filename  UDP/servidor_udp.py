import socket

HOST = 'localhost'
PORT = 10444

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

while True:
    msg = input("Cliente: ")
    client.send(msg.encode())

    if msg.upper() == "QUIT":
        break

    resposta = client.recv(1024).decode()
    print("Servidor:", resposta)

    if resposta.upper() == "QUIT":
        break

client.close()