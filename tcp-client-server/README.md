# Multithreaded TCP Client-Server

A raw implementation of a TCP client-server architecture using Python's `socket` library. This project demonstrates the fundamentals of network programming, including the 3-way handshake, blocking I/O, and handling concurrent connections via threading.

## 🚀 Features
- **Multithreaded Server:** Handles multiple clients simultaneously without blocking using Python's `threading` module.
- **Persistent Connections:** Maintains a connection loop allowing continuous 2-way communication.
- **Robust Error Handling:** Manages client disconnections gracefully without crashing the server.
- **Zero Frameworks:** Built purely on standard libraries to understand the low-level mechanics of TCP/IP.

## 🛠️ Concepts Applied
- **Socket Programming:** Creating endpoints for communication (`AF_INET`, `SOCK_STREAM`).
- **TCP Protocol:** Ensuring reliable, ordered delivery of byte streams.
- **Concurrency:** Using threads to allow the server to `accept()` new connections while processing existing ones.
- **Encoding/Decoding:** Marshalling string data into bytes for network transmission.

