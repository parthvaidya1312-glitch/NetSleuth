# 🔍 NetSleuth

**A Python-based network security learning project focused on network discovery concepts, service identification, and assessment reporting.**

NetSleuth is a beginner-friendly cybersecurity project inspired by network assessment tools. It is being developed to help understand networking, Python programming, security observations, and report presentation.

## ✨ Project Features

- **Network Scanning:** Basic TCP port-scanning functionality.
- **Multithreading:** Concurrent task execution using Python's ThreadPoolExecutor.
- **Service Identification:** Basic service-name identification.
- **Banner Grabbing:** Best-effort collection of service banner information.
- **Input Validation:** Basic validation for user inputs.
- **TXT Reports:** Human-readable report generation.
- **JSON Reports:** Structured report generation.
- **Web Dashboard:** Static frontend preview for project information and report presentation.

> **Note:** The web dashboard is currently a frontend preview and is not integrated with the command-line project functionality.

## 🛠️ Technologies Used

- Python 3
- HTML5
- CSS3
- JavaScript
- Socket Programming
- JSON
- Linux / Kali Linux
- Git and GitHub

## 📁 Project Structure

```text
NetSleuth/
│
├── learning/
│   ├── flask-practice/
│   └── database-practice/
│
├── netsleuth/
│   └── scanner.py
│
├── reports/
│   ├── scan_report.txt
│   └── scan_report.json
│
├── web/
│   ├── templates/
│   │   ├── index.html
│   │   ├── reports.html
│   │   └── about.html
│   │
│   └── static/
│       └── css/
│           └── style.css
│
├── README.md
└── LICENSE
```

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/parthvaidya1312-glitch/NetSleuth.git
```

Navigate into the project directory:

```bash
cd NetSleuth
```

**Requirements:** Python 3. The current command-line project uses Python's standard library.

## 📊 Reporting

NetSleuth currently supports two report formats:

- **TXT:** Human-readable report.
- **JSON:** Structured report data.

PDF report generation and automatic report listing on the web dashboard are planned improvements.

## 🌐 Web Dashboard

The project includes a frontend dashboard with:

- Home page
- Reports page
- About page
- Navigation menu
- Project information

The dashboard is currently a static frontend preview. Live data integration is not yet implemented.

## ⚠️ Current Limitations

- Currently focused on TCP-based functionality.
- Service identification depends on the local system's service database.
- Banner collection depends on the target service's response.
- No advanced vulnerability assessment is currently implemented.
- The web dashboard is not connected to the command-line project.
- PDF report generation is planned.

## 🔐 Responsible Usage

NetSleuth is intended for educational purposes and authorized security assessment.

Only use security-testing functionality on your own systems, localhost, or networks for which you have explicit permission.

Never test systems or infrastructure without authorization.

## 🎯 Project Goals

The goal of NetSleuth is to develop practical knowledge of:

- Python programming
- Computer networking
- Network security fundamentals
- Security assessment concepts
- Report generation and presentation
- Web development and project documentation

## 🚀 Future Improvements

- Professional PDF report presentation
- Improved dashboard design and branding
- Better report organization
- Security findings explanations
- Risk and prevention recommendations
- Enhanced project documentation

## 👨‍💻 Author

**Parth Subhash Vaidya**

GitHub: [@parthvaidya1312-glitch](https://github.com/parthvaidya1312-glitch)

---

⭐ If you find this project interesting, consider giving the repository a star!
