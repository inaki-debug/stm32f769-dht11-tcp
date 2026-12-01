import socket

HOST = "192.168.50.1"
PORT = 5000

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen(1)
    print(f"Servidor TCP escuchando en {HOST}:{PORT}...")

    while True:
        conn, addr = server.accept()
        print(f"STM32 conectado desde {addr}")
        with conn:
            while True:
                data = conn.recv(1024)
                if not data:
                    print("STM32 desconectado. Esperando reconexion...")
                    break
                print(data.decode("utf-8", errors="ignore").strip())