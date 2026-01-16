import socket
import threading

# 1. Configuration
HOST = '127.0.0.1'  # Localhost (this computer)
PORT = 65432        # Ports > 1023 are non-privileged ports

def handle_client(conn, addr):
    """
    Function to handle a single client connection independently.
    """
    print(f"[NEW CONNECTION] {addr} connected.")

    connected = True
    while connected:
        try:
            # 2. Receive Data (Blocking Call)
            # We wait here until data arrives. 1024 is the buffer size (bytes).
            msg = conn.recv(1024).decode('utf-8')

            # If msg is empty, the client disconnected
            if not msg:
                break

            print(f"[{addr}] says: {msg}")

            # 3. Send Response (Echo)
            response = f"Server received: {msg}"
            conn.send(response.encode('utf-8'))

        except ConnectionResetError:
            break

    conn.close()
    print(f"[DISCONNECTED] {addr} disconnected.")

def start_server():
    # 4. Create Socket (IPv4, TCP)
    # AF_INET = IPv4, SOCK_STREAM = TCP
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # 5. Bind socket to address
    server.bind((HOST, PORT))

    # 6. Listen for connections
    server.listen()
    print(f"[LISTENING] Server is listening on {HOST}:{PORT}")

    while True:
        # 7. Accept Connection
        # This blocks until a client connects
        conn, addr = server.accept()

        # 8. Start a new thread for this client
        # This ensures the main loop can go back to 'server.accept()' immediately
        thread = threading.Thread(target=handle_client, args=(conn, addr))
        thread.start()
        print(f"[ACTIVE CONNECTIONS] {threading.active_count() - 1}")

if __name__ == "__main__":
    print("[STARTING] Server is starting...")
    start_server()
