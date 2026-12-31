# NetSleuth

**Network Assessment and Reporting Platform — college cybersecurity project**

NetSleuth is a learning-oriented platform for importing, displaying and reporting network assessment results produced by external tools. The included browser dashboard does **not** perform live network scanning and does not independently verify imported observations.

## Current features

- Dark, responsive web dashboard with Dashboard, Reports and About pages.
- Target and port-range configuration preview (preview only; no network traffic).
- Import of external assessment results in the `netsleuth-assessment-v1` JSON format.
- Basic schema and field validation before results are stored in browser local storage.
- Results table populated from imported data.
- TXT and JSON report downloads.
- Print-friendly report page; choose **Save as PDF** in the browser print dialog.

## Project structure

```text
NetSleuth/
├── web/
│   ├── templates/
│   │   ├── index.html
│   │   ├── reports.html
│   │   └── about.html
│   └── static/
│       └── css/
│           └── style.css
├── sample_assessment.json
└── README.md
```

Keep your existing logo at `web/static/images/logo.png` if it is already present in your repository. The supplied update ZIP does not replace or include your original logo.

## Run the dashboard

The pages are written as static HTML and use browser JavaScript. From the project root, a simple local server can be started with:

```bash
python3 -m http.server 8000
```

Then open:

```text
http://localhost:8000/web/templates/index.html
```

If your repository uses a different folder structure, adjust the URL and relative asset paths accordingly. Do not open the page from a different directory without checking those paths.

## Import format

From the Dashboard, select a JSON file and click **Import Results**. The file must follow this structure:

```json
{
  "schema": "netsleuth-assessment-v1",
  "metadata": {
    "target": "192.0.2.10",
    "source": "Name of external tool",
    "assessedAt": "2026-12-31",
    "notes": "Optional context"
  },
  "results": [
    {
      "port": 22,
      "protocol": "TCP",
      "service": "SSH",
      "state": "open",
      "details": "Observation supplied by the external tool"
    }
  ]
}
```

A sample file is included as `sample_assessment.json`. Its entries are illustrative placeholders, not genuine scan results. Replace them with authorized assessment output before demonstrating real findings.

## Reporting

After importing data, open Reports. NetSleuth can export the stored data as JSON or a readable TXT file. For PDF, use **Print / Save PDF**, then select **Save as PDF** in Chrome's print dialog.

Imported data is stored in browser local storage for the same browser origin. It is not uploaded to a server. Clearing site data or using a different browser/profile may remove or hide the stored assessment.

## Important limitations

- The dashboard does not scan networks or establish network connections.
- Import validation checks the expected structure and basic field limits; it does not prove that results are accurate or authentic.
- Only import results from systems and networks you are authorized to assess.
- The static dashboard is not yet connected to a Python backend.
- Browser local storage is suitable for a college demonstration, not a secure multi-user production deployment.

## Technologies

Python 3, HTML5, CSS3, JavaScript, JSON, Kali Linux, VMware, Chrome, Git and GitHub.

## Responsible use

Use external assessment tools only against localhost, systems you own, or networks for which you have explicit permission. Do not test third-party infrastructure without authorization.

## Author

Parth Subhash Vaidya  
GitHub: https://github.com/parthvaidya1312-glitch/NetSleuth
