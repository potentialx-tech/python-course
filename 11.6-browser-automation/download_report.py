# Log in to a portal and download a report, without touching the mouse
import os

from playwright.sync_api import sync_playwright

PORTAL = "http://localhost:8000/"
USER = os.environ.get("PORTAL_USER", "demo")
PASSWORD = os.environ.get("PORTAL_PASSWORD", "demo123")
MONTH = "october"

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    page.set_default_timeout(5000)
    page.goto(PORTAL)
    print("Title:", page.title())

    page.get_by_label("Username").fill(USER)
    page.get_by_label("Password").fill(PASSWORD)
    page.get_by_role("button", name="Log in").click()
    page.wait_for_url("**/reports.html")
    print("Inside:", page.get_by_role("heading").inner_text())

    page.get_by_label("Month").select_option(MONTH)
    with page.expect_download() as waiting:
        page.get_by_role("button", name="Download report").click()
    destination = f"report-{MONTH}.csv"
    waiting.value.save_as(destination)
    with open(destination, encoding="utf-8") as file:
        lines = file.readlines()
    print("Downloaded:", destination, "with", len(lines), "lines")
    browser.close()
