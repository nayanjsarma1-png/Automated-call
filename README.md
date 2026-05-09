# Automated Phone Call

A Python script that places an automated voice call with a custom text-to-speech message using the Twilio API.

## What It Does

Calls a target number from a Twilio number and speaks a custom message using Twilio's TwiML `<Say>` verb.

## Setup

1. Clone the repo
2. Create a `.env` file in the root folder with the following:

```
SID=your_twilio_account_sid
AUTH_KEY=your_twilio_auth_token
TO_NUMBER=+91xxxxxxxxxx
FROM_NUMBER=your_twilio_number
```

3. Install dependencies:

```
pip install -r requirements.txt
```

4. Run:

```
python main.py
```

## Scheduling with GitHub Actions

The workflow in `.github/workflows/` runs this script on a cron schedule via GitHub Actions. Secrets are stored in GitHub Secrets — never in the codebase.

## Dependencies

- [twilio](https://pypi.org/project/twilio/)
- [python-dotenv](https://pypi.org/project/python-dotenv/)
