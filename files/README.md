# Gateway App Auto-Updater (Template)

Automates filling in the "Gateway Applikation Update" web form (serial number +
gateway IP) and clicking through the "Verfügbarkeit prüfen" / "Update Gateway App"
buttons, one browser tab per row in a CSV file.

This repo is a **template**. It contains no real serial numbers, IP addresses,
or internal URLs — those should stay local and untracked (see
[Security notes](#security-notes) below).

## Requirements

- Python 3.9+
- [Playwright](https://playwright.dev/python/) for browser automation

## Setup

```bash
# (Recommended) create a virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install playwright
python3 -m playwright install chromium
```

## Usage

1. Copy the template script and remove the `.template` suffix:
   ```bash
   cp fill_gateways.template.py fill_gateways.py
   ```
2. Open `fill_gateways.py` and set:
   - `URL` — your actual gateway configuration page (e.g. `http://10.12.0.6:5000/`)
   - `CHECK_BUTTON_LABEL` / `UPDATE_BUTTON_LABEL` — only if your UI's button text differs
3. Copy the example CSV and fill in your real data:
   ```bash
   cp gateways.example.csv gateways.csv
   ```
   Edit `gateways.csv` with your real serial numbers and IPs:
   ```csv
   seriennummer,ip
   JUC 0001,192.168.99.101
   JUC 0002,192.168.99.102
   ```
4. Run it:
   ```bash
   python3 fill_gateways.py
   ```

This opens one browser tab per row, fills in the serial number and IP fields,
clicks "Verfügbarkeit prüfen", waits 2 seconds, then clicks "Update Gateway App".
All tabs stay open until you press Enter in the terminal.

## How it works

- Reads rows from `gateways.csv`.
- For each row, opens a new tab, navigates to `URL`, and fills the form fields
  by their HTML `name` attribute (`serial_number`, `ip_address`) rather than
  their `<label>`, since the labels aren't linked to the inputs via `for`/`id`.
- Clicks the two buttons by their visible text using Playwright's
  `get_by_role("button", name=...)`.

## Security notes

- **`fill_gateways.py` and `gateways.csv` are gitignored.** Only the
  `.template.py` and `.example.csv` versions (with placeholder data) are meant
  to be committed.
- Never commit real internal IP addresses, gateway serial numbers, or
  hostnames to a public repository — this can expose internal network
  topology to anyone who finds the repo.
- If this tool will run against a gateway reachable from the public internet
  (not just a local/internal network), make sure the update endpoint requires
  authentication before relying on this script for automation.
- Double-check `.gitignore` is in place *before* your first `git add` /
  `git commit`, and run `git status` to confirm `fill_gateways.py` and
  `gateways.csv` aren't staged.

## Customizing

- **Different wait time:** adjust `CHECK_WAIT_MS` in the script if your
  gateway's availability check takes longer than 2 seconds to respond.
- **Multiple tabs of the same URL:** see the CSV format above — every row
  opens its own tab, so duplicate a row with different values if needed.
