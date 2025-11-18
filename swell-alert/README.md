# Swell Alert for Buoy 46267

This repo checks the swell height from the NDBC buoy 46267 station page and sends a free SMS to 206-851-8800 via the Sprint email-to-SMS gateway whenever the Swell Height (SwH) is **3.0 ft or greater**.

## How it works

- GitHub Actions runs `swell_alert.py` every 30 minutes.
- The script fetches: https://www.ndbc.noaa.gov/station_page.php?station=46267
- It parses the **Swell Height (SwH)** from the Wave Summary.
- If `SwH >= 3.0` ft, it sends an email to `2068518800@messaging.sprintpcs.com`, which arrives as a text message.

## Setup

1. Create a new repository on GitHub.
2. Upload the contents of this folder (or import the ZIP).
3. Go to **Settings → Secrets and variables → Actions** and add:

- `ALERT_EMAIL_USER` = the email address you want to send from (e.g. a dedicated Gmail).
- `ALERT_EMAIL_PASS` = the password or app-specific password for that email.

4. Go to the **Actions** tab, open the **Swell Alert** workflow, and click **Run workflow** to test.
5. If the swell is currently >= 3.0 ft, you should receive a text.

By default, the workflow runs every 30 minutes via the cron expression in `.github/workflows/swell-alert.yml`.
