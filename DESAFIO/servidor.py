import socket

HOST = 'localhost'
PORT = 10444

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

print("Servidor aguardando conexão...")

conn, addr = server.accept()
print("Conectado com:", addr)

while True:
    opcao = conn.recv(1024).decode()

    if opcao == "MSG":
        msg = conn.recv(1024).decode()
        print("Cliente:", msg)

        resposta = input("Servidor: ")
        conn.send(resposta.encode())

    elif opcao == "FILE":
        nome = conn.recv(1024).decode()
        dados = conn.recv(1024)

        with open("recebido_" + nome, "wb") as f:
            f.write(dados)

        print("Arquivo recebido:", nome)

    elif opcao == "QUIT":
        break

conn.close()
server.close()