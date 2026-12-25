import socket
import json
import os
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor


# Get service name from port number
def get_service_name(port):
    try:
        return socket.getservbyport(port, "tcp")
    except OSError:
        return "unknown"


# Scan a single port
def scan_port(host, port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1)

        result = s.connect_ex((host, port))
        s.close()

        return port, result == 0

    except OSError:
        return port, False


# Grab banner from an open port
def grab_banner(host, port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(2)

        s.connect((host, port))

        try:
            data = s.recv(1024)

            if not data:
                s.send(b"HEAD / HTTP/1.0\r\n\r\n")
                data = s.recv(1024)

        except socket.timeout:
            s.send(b"HEAD / HTTP/1.0\r\n\r\n")
            data = s.recv(1024)

        s.close()

        text = data.decode(errors="ignore")

        for line in text.splitlines():
            if line.lower().startswith("server:"):
                return line.strip()

        if text.strip():
            return text.splitlines()[0].strip()

        return "no banner"

    except OSError:
        return "no banner"


# Take user input
host = input("Enter target IP or hostname: ")

try:
    start_port = int(input("Enter starting port: "))
    end_port = int(input("Enter ending port: "))

except ValueError:
    print("Ports must be numbers!")
    exit()


# Validate port range
if start_port > end_port:
    print("Invalid port range!")
    exit()

if start_port < 1 or start_port > 65535 or end_port < 1 or end_port > 65535:
    print("Invalid port number! Use ports between 1 and 65535.")
    exit()


# Start scanning
print("\nScanning", host, "from port", start_port, "to", end_port)

open_ports = []

ports = range(start_port, end_port + 1)

with ThreadPoolExecutor(max_workers=50) as pool:

    results = pool.map(lambda p: scan_port(host, p), ports)

    for port, is_open in results:

        if is_open:
            name = get_service_name(port)
            banner = grab_banner(host, port)

            open_ports.append({
                "port": port,
                "service": name,
                "banner": banner
            })

            print(
                "Port", port,
                "is OPEN (" + name + ") |",
                banner
            )


print("\nScan complete!")


# Prepare report information
scan_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

report_data = {
    "target": host,
    "start_port": start_port,
    "end_port": end_port,
    "scan_time": scan_time,
    "open_ports": open_ports
}


# Make sure the reports folder exists
os.makedirs("reports", exist_ok=True)


# Save TXT report
with open("reports/scan_report.txt", "w") as file:

    file.write("NETSLEUTH SCAN REPORT\n")
    file.write("=====================\n\n")

    file.write("Target: " + host + "\n")
    file.write("Port Range: " + str(start_port) + "-" + str(end_port) + "\n")
    file.write("Scan Time: " + scan_time + "\n\n")

    file.write("OPEN PORTS\n")
    file.write("----------\n")

    if open_ports:
        for item in open_ports:
            file.write(
                "Port: " + str(item["port"]) +
                " | Service: " + item["service"] +
                " | Banner: " + item["banner"] + "\n"
            )
    else:
        file.write("No open ports found.\n")


# Save JSON report
with open("reports/scan_report.json", "w") as file:
    json.dump(report_data, file, indent=4)


print("\nReports saved successfully!")
print("TXT Report: reports/scan_report.txt")
print("JSON Report: reports/scan_report.json")
