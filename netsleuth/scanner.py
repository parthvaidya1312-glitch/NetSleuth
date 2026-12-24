import socket
from concurrent.futures import ThreadPoolExecutor


def get_service_name(port):
    try:
        return socket.getservbyport(port)
    except OSError:
        return "unknown"


def scan_port(host, port):
    s = socket.socket()
    s.settimeout(1)
    result = s.connect_ex((host, port))
    s.close()
    return port, result == 0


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

ports = range(start_port, end_port + 1)

with ThreadPoolExecutor(max_workers=50) as pool:
    results = pool.map(lambda p: scan_port(host, p), ports)

    for port, is_open in results:
        if is_open:
            name = get_service_name(port)
            print("Port", port, "is OPEN (" + name + ")")

print("Scan complete!")
