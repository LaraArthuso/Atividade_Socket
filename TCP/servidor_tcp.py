import socket

HOST = 'localhost'
PORT = 10444

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

print("Servidor TCP aguardando conexão...")

conn, addr = server.accept()
print("Conectado com:", addr)

while True:
    msg = conn.recv(1024).decode()
    print("Cliente:", msg)

    if msg.upper() == "QUIT":
        break

    resposta = input("Servidor: ")
    conn.send(resposta.encode())

    if resposta.upper() == "QUIT":
        break

conn.close()
server.close()