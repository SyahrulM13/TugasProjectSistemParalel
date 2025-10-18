import socket
import threading

# Fungsi untuk menerima pesan dari server
def receive_messages(client_socket):
    while True:
        try:
            message = client_socket.recv(1024).decode()
            if not message:
                break
            print("\r" + message + "\n> ", end="")
        except:
            print("Koneksi ke server terputus.")
            client_socket.close()
            break

# Fungsi untuk mengirim pesan ke server
def send_messages(client_socket, username):
    while True:
        message = input("> ")
        if message.lower() == "exit":
            client_socket.close()
            break
        full_message = f"{username}: {message}"
        client_socket.send(full_message.encode())

# Fungsi utama client
def main():
    host = "127.0.0.1"
    port = 5555
    username = input("Masukkan nama Anda: ")

    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        client_socket.connect((host, port))
        print("Terhubung ke server.")
    except:
        print("Gagal terhubung ke server.")
        return

    # Jalankan thread untuk menerima dan mengirim pesan
    thread_receive = threading.Thread(target=receive_messages, args=(client_socket,))
    thread_receive.start()

    thread_send = threading.Thread(target=send_messages, args=(client_socket, username))
    thread_send.start()

if __name__ == "__main__":
    main()
