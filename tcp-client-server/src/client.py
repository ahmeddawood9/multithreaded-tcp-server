import socket

HOST = '127.0.0.1' # The server's IP address
PORT = 65432       # The port the server is listening on

def start_client():
    # 1. Create Socket
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # 2. Connect to Server (Initiates 3-Way Handshake)
    print("Attempting to connect...")
    client.connect((HOST, PORT))
    print("Connected to server!")

    while True:
        # 3. Input message
        msg = input("Enter message (or 'quit' to exit): ")

        if msg.lower() == 'quit':
            break

        # 4. Send Data
        client.send(msg.encode('utf-8'))

        # 5. Receive Response
        response = client.recv(1024).decode('utf-8')
        print(f"Server Response: {response}")

    client.close()

if __name__ == "__main__":
    start_client()
