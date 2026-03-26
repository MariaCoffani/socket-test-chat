import socket

SERVER_IP = '127.0.0.1' 
SERVER_PORT = 12345

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:
    client_socket.connect((SERVER_IP, SERVER_PORT))
    print(f"Connesso al server {SERVER_IP}:{SERVER_PORT}")

    while True:
        messaggio = input("Tu: ")

        if messaggio.lower() == "exit":
            print("Chiusura connessione...")
            break

        client_socket.sendall(messaggio.encode())

        data = client_socket.recv(1024)
        print(f"Server: {data.decode()}")

except Exception as e:
    print("Errore:", e)

finally:
    client_socket.close()
    print("Connessione chiusa")