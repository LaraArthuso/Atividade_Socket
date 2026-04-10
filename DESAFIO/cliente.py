import socket

HOST = 'localhost'
PORT = 10444

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

while True:
    print("\n1 - Enviar mensagem")
    print("2 - Enviar arquivo")
    print("3 - Sair")

    op = input("Escolha: ")

    if op == "1":
        client.send("MSG".encode())
        msg = input("Digite a mensagem: ")
        client.send(msg.encode())

        resposta = client.recv(1024).decode()
        print("Servidor:", resposta)

    elif op == "2":
        client.send("FILE".encode())

        nome = input("Nome do arquivo: ")

        try:
            with open(nome, "rb") as f:
                dados = f.read()

            client.send(nome.encode())
            client.send(dados)

            print("Arquivo enviado!")

        except:
            print("Erro ao abrir arquivo!")

    elif op == "3":
        client.send("QUIT".encode())
        break

client.close()