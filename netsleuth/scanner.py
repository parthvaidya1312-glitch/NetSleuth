import socket


def get_service_name(port):
    try:
        return socket.getservbyport(port)
    except OSError:
        return "unknown"

host = input("Enter target IP: ")
try:
    start_port = int(input("Enter starting port: "))
    end_port = int(input("Enter ending port: "))
except ValueError:
    print("Ports must be numbers!")
    exit()

if start_port > end_port:
    print("Invalid port range!")
    exit()

if start_port < 1 or start_port > 65535 or end_port < 1 or end_port > 65535:
    print("Invalid port number! Use ports between 1 and 65535.")
    exit()

print("Scanning", host, "from port", start_port, "to", end_port)

for port in range(start_port, end_port + 1):
    s = socket.socket()
    s.settimeout(0.5)
    result = s.connect_ex((host, port))

    if result == 0:
        name = get_service_name(port)
        print("Port", port, "is OPEN (" + name + ")")

    s.close()

print("Scan complete!")
