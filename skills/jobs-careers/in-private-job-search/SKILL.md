---
name: in-private-job-search
description: Search private jobs by role and city on public job boards and rank them by fit (naukri, fresher job, job search, Adzuna).
homepage: https://developer.adzuna.com/
metadata:
  {
    "openclaw": { "emoji": "💼" },
    "india":
      {
        "area": "jobs-careers",
        "access": "public_page",
        "languages": ["en", "hi"],
        "users": ["graduates", "urban-youth"],
        "evidence": "https://ddnews.gov.in/en/ncs-portal-records-17-68-lakh-active-vacancies-2-89-crore-active-jobseekers/",
        "checked": "2026-12-19",
      },
  }
---

# Private job search by role and city

## When to use

- "Delhi me accountant job"
- "Bangalore me fresher developer job"
- "Find me data entry jobs in Pune"

## What you need

Role, city, experience level and any pay or work-from-home wish. Ask for the user's skills if they want a fit ranking.

## Steps

1. Use the Adzuna API at https://developer.adzuna.com/ with an app_id and app_key the user gets by self-signup. India ('in') support and non-commercial terms were not confirmed on the pages checked on 2026-12-19, so check the docs first and tell the user if India is not supported.
2. Naukri, Indeed and LinkedIn have no free official API. Do not scrape them; give the user a search link only if they ask.
3. Search with the role and city. Read each job's title, company, location, pay if shown and the apply link.
4. Rank the jobs by fit to the user's skills and experience, and say why in one line each.
5. Warn about fraud: a real employer does not ask for a fee. If a job asks for money, point to the `in-report-job-fraud` skill. If the API fails or the key is missing, say so and ask the user to set up the key.

## Privacy

Do not keep the user's phone number, address or resume after the search. Keep the app_id and app_key only in the user's own config.

## Reply

Answer in the user's language.
First line: the key fact (date, status or answer).
Then the next action and the official link to check.

## Sources

https://developer.adzuna.com/
https://ddnews.gov.in/en/ncs-portal-records-17-68-lakh-active-vacancies-2-89-crore-active-jobseekers/
