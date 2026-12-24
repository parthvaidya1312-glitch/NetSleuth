# 🔍 NetSleuth

**A Python-based multithreaded TCP port scanner with service identification, banner grabbing, and automated scan reports.**

NetSleuth is a beginner-friendly network scanning project inspired by tools like Nmap. It helps users identify open TCP ports on a target host and collect basic service information.

## ✨ Features

- **TCP Port Scanning:** Detect open TCP ports.
- **Multithreading:** Scan multiple ports concurrently using Python's ThreadPoolExecutor.
- **Service Identification:** Identify common service names using the system's service database.
- **Banner Grabbing:** Retrieve basic banner information from accessible services.
- **Input Validation:** Validate port numbers and port ranges.
- **TXT Reports:** Save scan results in readable text format.
- **JSON Reports:** Export structured scan results in JSON format.

## 🛠️ Technologies Used

- Python 3
- Socket Programming
- ThreadPoolExecutor
- JSON
- Linux / Kali Linux

## 📁 Project Structure

```text
NetSleuth/
│
├── netsleuth/
│   └── scanner.py
│
├── reports/
│   ├── scan_report.txt
│   └── scan_report.json
│
├── README.md
└── LICENSE
```

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/parthvaidya1312-glitch/NetSleuth.git
```

Navigate into the project:

```bash
cd NetSleuth
```

No external Python packages are currently required. The project uses Python's standard library.

## 🚀 Usage

Run the scanner:

```bash
python3 netsleuth/scanner.py
```

Enter the target host and port range when prompted.

Example:

```text
Enter target IP or hostname: 127.0.0.1
Enter starting port: 7990
Enter ending port: 8010
```

## 📊 Sample Output

```text
Scanning 127.0.0.1 from port 7990 to 8010

Port 8000 is OPEN (unknown) |
Server: SimpleHTTP/0.6 Python/3.x

Scan complete!

Reports saved successfully!
TXT Report: reports/scan_report.txt
JSON Report: reports/scan_report.json
```

## 📄 Scan Reports

After a scan, NetSleuth generates:

- `reports/scan_report.txt` – Human-readable scan report.
- `reports/scan_report.json` – Structured scan data.

The reports contain the target, port range, scan timestamp, and detected open ports.

## ⚠️ Limitations

- Currently supports TCP connect scanning, not UDP scanning.
- Service names are based on the local system service database.
- Banner grabbing is best-effort and depends on the target service's response.
- It does not currently perform operating-system detection or advanced vulnerability analysis.

## 🔐 Responsible Usage

Use NetSleuth only on your own systems, localhost, or networks for which you have explicit authorization.

## 🎯 Project Goal

This project is being developed as a practical learning experience in Python programming, computer networking, socket programming, and cybersecurity fundamentals.

## 👨‍💻 Author

**Parth Subhash Vaidya**

GitHub: [@parthvaidya1312-glitch](https://github.com/parthvaidya1312-glitch)

---

⭐ If you find this project interesting, consider giving the repository a star!
