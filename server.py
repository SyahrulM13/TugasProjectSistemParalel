import socket
import threading

# Daftar semua client yang terhubung
clients = []

# Fungsi untuk menyiarkan pesan ke semua client
def broadcast(message, client_socket):
    for client in clients:
        if client != client_socket:
            try:
                client.send(message)
            except:
                clients.remove(client)

# Fungsi untuk menangani tiap client yang terhubung
def handle_client(client_socket, address):
    print(f"[TERHUBUNG] {address} terhubung ke server.")
    while True:
        try:
            message = client_socket.recv(1024)
            if not message:
                break
            print(f"[{address}] {message.decode()}")
            broadcast(message, client_socket)
        except:
            break
    print(f"[PUTUS] {address} terputus.")
    clients.remove(client_socket)
    client_socket.close()

# Fungsi utama server
def main():
    host = "127.0.0.1"
    port = 5555
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((host, port))
    server.listen(5)
    print(f"[MENUNGGU KONEKSI] Server berjalan di {host}:{port}")

    while True:
        client_socket, address = server.accept()
        clients.append(client_socket)
        thread = threading.Thread(target=handle_client, args=(client_socket, address))
        thread.start()

if __name__ == "__main__":
    main()
