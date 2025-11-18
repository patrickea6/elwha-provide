import re
import smtplib
import ssl
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

import requests

STATION_URL = "https://www.ndbc.noaa.gov/station_page.php?station=46267"
THRESHOLD_FT = 3.0

def get_swell_height():
    """Fetch buoy page and parse Swell Height (SwH) in feet."""
    resp = requests.get(STATION_URL, timeout=20)
    resp.raise_for_status()
    html = resp.text

    # Look for: Swell Height (SwH): 3.1 ft
    match = re.search(r"Swell Height \(SwH\):\s*([\d.]+)\s*ft", html)
    if not match:
        raise ValueError("Could not find Swell Height (SwH) on page")

    return float(match.group(1))


def send_email_sms(swell_height):
    """Send an email (which goes to phone via Sprint SMS gateway)."""

    smtp_server = "smtp.gmail.com"
    smtp_port = 465

    email_user = os.environ["ALERT_EMAIL_USER"]
    email_pass = os.environ["ALERT_EMAIL_PASS"]

    # Your number — already filled in
    sms_to = "2068518800@messaging.sprintpcs.com"

    subject = f"Swell {swell_height:.1f} ft at 46267"
    body = f"Swell Height (SwH) is {swell_height:.1f} ft at buoy 46267 (>= {THRESHOLD_FT} ft)."

    msg = MIMEMultipart()
    msg["From"] = email_user
    msg["To"] = sms_to
    msg["Subject"] = subject
    msg.attach(MIMEText(body, "plain"))

    context = ssl.create_default_context()
    with smtplib.SMTP_SSL(smtp_server, smtp_port, context=context) as server:
        server.login(email_user, email_pass)
        server.sendmail(email_user, sms_to, msg.as_string())


def main():
    swell = get_swell_height()
    print(f"Current swell height: {swell} ft")

    if swell >= THRESHOLD_FT:
        print("Above threshold, sending SMS email...")
        send_email_sms(swell)
    else:
        print("Below threshold, no alert sent.")


if __name__ == "__main__":
    main()
