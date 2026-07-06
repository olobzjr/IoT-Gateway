import csv
from playwright.sync_api import sync_playwright

# TODO: Replace with your actual gateway configuration URL
URL = "http://<GATEWAY_IP>:<PORT>/"

# CSV file containing serial numbers and IP addresses to fill in
CSV_FILE = "gateways.csv"

# TODO: Replace with the exact button labels shown on your gateway's web UI
CHECK_BUTTON_LABEL = "Verfügbarkeit prüfen"
UPDATE_BUTTON_LABEL = "Update Gateway App"

# Wait time (ms) after clicking the check button, before clicking update
CHECK_WAIT_MS = 2000


def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()

        with open(CSV_FILE, newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))

        pages = []
        for row in rows:
            page = context.new_page()
            page.goto(URL)
            page.wait_for_selector('input[name="serial_number"]')

            page.fill('input[name="serial_number"]', row["seriennummer"])
            page.fill('input[name="ip_address"]', row["ip"])

            page.get_by_role("button", name=CHECK_BUTTON_LABEL).click()
            page.wait_for_timeout(CHECK_WAIT_MS)
            page.get_by_role("button", name=UPDATE_BUTTON_LABEL).click()

            pages.append(page)

        input("Press Enter to close all tabs...")
        browser.close()


if __name__ == "__main__":
    run()
