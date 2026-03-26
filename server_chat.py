import socket

SERVER_IP = '127.0.0.1' 
SERVER_PORT = 12345

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((SERVER_IP, SERVER_PORT))
server_socket.listen(5)

print(f"Server in ascolto su {SERVER_IP}:{SERVER_PORT}")

while True:
    print("\nIn attesa di connessione...")
    connection, client_address = server_socket.accept()

    print(f"Connesso a: {client_address}")

    try:
        while True:
            data = connection.recv(1024)

            if not data:
                print("Client disconnesso")
                break

            messaggio = data.decode()
            print(f"Client: {messaggio}")

            # risposta del server
            risposta = input("Rispondi: ")

            if risposta.lower() == "exit":
                print("Chiusura connessione...")
                break

            connection.sendall(risposta.encode())

    except Exception as e:
        print("Errore:", e)

    finally:
        connection.close()
        print("Connessione chiusa")