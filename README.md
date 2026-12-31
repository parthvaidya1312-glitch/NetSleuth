# NetSleuth

**A Beginner-Friendly Cybersecurity Assessment Reporting Dashboard**

NetSleuth is a cybersecurity learning project designed to help users import, visualize, and organize network assessment results through a clean, dark-themed web dashboard.

The dashboard accepts structured JSON assessment data, displays the results in an organized format, and allows users to export reports for documentation and review.

## Features

- **JSON Import:** Import assessment results using the NetSleuth JSON format.
- **Dashboard:** View imported assessment information in a structured interface.
- **Reports:** Review assessment results in a dedicated reports section.
- **Report Export:** Download reports in JSON and TXT formats.
- **PDF Export:** Use the browser's print feature to save reports as PDF.
- **Responsive Interface:** Dark-themed design that adapts to different screen sizes.
- **Sample Assessment:** Includes illustrative sample data for demonstration.
- **Data Validation:** Checks the imported JSON structure and supported fields before processing.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3 | Project learning and backend concepts |
| HTML5 | Webpage structure |
| CSS3 | Styling and responsive design |
| JavaScript | Dashboard interactions and data handling |
| JSON | Assessment data format |
| Kali Linux | Development environment |
| Git & GitHub | Version control and project hosting |

## Project Structure

```text
NetSleuth/
│
├── netsleuth/
│
├── web/
│   ├── templates/
│   │   ├── index.html
│   │   ├── reports.html
│   │   └── about.html
│   │
│   └── static/
│       ├── css/
│       │   └── style.css
│       └── images/
│           └── logo.png
│
├── reports/
│
├── sample_assessment.json
├── README.md
└── .gitignore
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/parthvaidya1312-glitch/NetSleuth.git
```

### 2. Open the project folder

```bash
cd NetSleuth
```

### 3. Run the dashboard

The current web dashboard uses static HTML, CSS and browser JavaScript.

Start a simple local web server from the project root:

```bash
python3 -m http.server 8000
```

Open the following address in your browser:

```text
http://localhost:8000/web/templates/index.html
```

Keep the terminal running while using the dashboard. Press `Ctrl + C` to stop the local server.

## Importing Assessment Data

NetSleuth accepts assessment data in JSON format.

The included `sample_assessment.json` file demonstrates the expected structure.

### Example JSON

```json
{
  "schema": "netsleuth-assessment-v1",
  "metadata": {
    "target": "192.0.2.10",
    "source": "Example external assessment tool",
    "assessedAt": "2026-12-31",
    "notes": "Illustrative sample only."
  },
  "results": [
    {
      "port": 22,
      "protocol": "TCP",
      "service": "SSH",
      "state": "open",
      "details": "Example entry for demonstration."
    },
    {
      "port": 443,
      "protocol": "TCP",
      "service": "HTTPS",
      "state": "open",
      "details": "Example entry for demonstration."
    }
  ]
}
```

The sample uses a documentation-only IP address and illustrative results. It does not represent a real assessment.

### Import process

1. Open the Dashboard.
2. Select a JSON assessment file.
3. Click **Import Results**.
4. View the imported assessment information.
5. Open the Reports section to review and export the data.

## How It Works

1. Prepare assessment results using an external assessment tool.
2. Import the results into NetSleuth using the supported JSON format.
3. Validate and process the imported data.
4. Display the assessment information in the dashboard.
5. Generate and export reports for documentation.

**Note:** The current web dashboard processes imported assessment data. It does not perform live network scanning or automatically connect to external scanning tools.

## Reporting

NetSleuth provides multiple report options:

- **JSON:** Download the structured assessment data.
- **TXT:** Download a readable text report.
- **PDF:** Use the browser's Print / Save PDF option and select **Save as PDF** in the print dialog.

Imported assessment data is stored in browser local storage for the same browser origin. It is not uploaded to a server.

Clearing browser site data or using a different browser or profile may remove or hide the stored assessment.

## Current Limitations

- External assessment results must be imported manually.
- The dashboard does not currently perform live network scanning.
- Import validation checks the expected structure and basic field limits; it does not verify the authenticity or accuracy of imported observations.
- Assessment data must follow the supported JSON structure.
- The dashboard is not yet connected to a Python backend.
- Browser local storage is suitable for a college demonstration, not a secure multi-user production deployment.

## Future Improvements

- Database integration for storing assessment history.
- Improved report formatting.
- Additional JSON validation.
- More dashboard visualizations.
- Enhanced assessment documentation features.
- Backend integration for improved data management.

## Responsible Use

NetSleuth is an educational cybersecurity project.

Always ensure that any assessment data you import was collected with proper authorization. Only assess systems and networks that you own or have explicit permission to test.

## Author

**Parth Subhash Vaidya**

Cybersecurity and Information Technology Student

- GitHub: [parthvaidya1312-glitch](https://github.com/parthvaidya1312-glitch/NetSleuth)

---

*NetSleuth — Understand. Organize. Report.*

