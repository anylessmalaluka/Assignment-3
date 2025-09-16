import socket

def start_server():
    host = "127.0.0.1"
    port = 65432

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.bind((host, port))
        server.listen()
        print("Server is listening...")

        conn, addr = server.accept()
        with conn:
            print(f"Connected by {addr}")
            conn.sendall(b"Hello from server!")

start_server()


import socket

def start_client():
    host = "127.0.0.1"
    port = 65432

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        client.connect((host, port))
        message = client.recv(1024)
        print("Received:", message.decode())

start_client()