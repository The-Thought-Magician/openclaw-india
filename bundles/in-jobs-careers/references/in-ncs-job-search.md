---
name: in-ncs-job-search
description: Search government NCS portal vacancies by city, qualification and salary (NCS job search, 12th pass job, delivery job, naukri).
homepage: https://www.ncs.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🔍", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "jobs-careers",
        "access": "browser_login",
        "languages": ["hi", "en", "mr", "ta"],
        "users": ["jobseekers", "workers"],
        "evidence": "https://ddnews.gov.in/en/ncs-portal-records-17-68-lakh-active-vacancies-2-89-crore-active-jobseekers/",
        "checked": "2026-12-19",
      },
  }
---

# Job search on the NCS portal

## When to use

- "Pune me 12th pass job batao"
- "NCS par delivery job"
- "Search NCS for data entry jobs in Chennai"
- The user sends a related document, photo or message.

## What you need

The city or state, qualification, job type and the least salary wanted.
Ask for the city and qualification if missing.

## Steps

1. Open https://www.ncs.gov.in/ in the OpenClaw browser and use the job search page; listings are public and need no login.
2. Enter the keyword, location and qualification the user gave. Apply the salary filter if the page has one.
3. Read the first results: job title, employer, location, salary, qualification and the link.
4. Show the best matches and say how many results were found.
5. Applying needs the user's own NCS login. Do not apply; give the link and use `in-ncs-registration-help` if they have no account.
6. If a captcha or OTP appears, stop and ask the user to solve or type it themselves. If the page is down or has changed, say so, give the link and ask the user to try later. There is no documented open API, so only read what the page shows.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep the user's login details or phone number.

## Reply

Reply in the user's language. List up to five jobs with title, place, pay and link, then the next action.

## Sources

https://www.ncs.gov.in/
https://ddnews.gov.in/en/ncs-portal-records-17-68-lakh-active-vacancies-2-89-crore-active-jobseekers/
