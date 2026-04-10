import socket

HOST = 'localhost'
PORT = 10444

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

while True:
    msg = input("Cliente: ")
    client.sendto(msg.encode(), (HOST, PORT))

    if msg.upper() == "QUIT":
        break

    data, _ = client.recvfrom(1024)
    print("Servidor:", data.decode())

    if data.decode().upper() == "QUIT":
        break

client.close()