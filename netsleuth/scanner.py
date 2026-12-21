import socket

host = "127.0.0.1"
port = 8000

s = socket.socket()
s.settimeout(1)
result = s.connect_ex((host, port))

if result == 0:
    print("Port", port, "is OPEN")
else:
    print("Port", port, "is CLOSED")

s.close()
