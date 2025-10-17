# Open invu.ge with Selenium

This small project contains a single script, `test.py`, that opens https://invu.ge using Selenium and prints the page title.

Requirements
- Python 3.8+
- A Chromium-based browser (Google Chrome or Chromium) installed on Windows

Install dependencies (PowerShell):

```powershell
python -m pip install -r requirements.txt
```

Run (headful):

```powershell
python .\test.py
```

Run (headless):

```powershell
python .\test.py --headless
```

Notes
- Selenium Manager (bundled with recent selenium versions) will try to manage browser drivers automatically.
- If the script fails to start WebDriver, ensure a supported browser is installed and accessible in PATH.
