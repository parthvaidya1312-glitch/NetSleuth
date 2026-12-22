import socket


def get_service_name(port):
    try:
        return socket.getservbyport(port)
    except OSError:
        return "unknown"


host = "127.0.0.1"
start_port = 7995
end_port = 8085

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
