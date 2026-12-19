---
name: in-tnpsc-eligibility
description: Check TNPSC eligibility from a notification: age limit, community relaxation, qualification (TNPSC Group 4, age limit, BC MBC SC, vayathu varambu)
homepage: https://www.tnpsc.gov.in
metadata:
  {
    "openclaw": {
      "emoji": "📋"
    },
    "india": {
      "area": "state-tamil-nadu",
      "access": "document",
      "languages": [
        "ta",
        "en"
      ],
      "users": [
        "jobseekers"
      ],
      "evidence": "https://www.tnpsc.gov.in/",
      "checked": "2026-12-19"
    }
  }
---

# Check TNPSC eligibility

## When to use

- "Group 4 age limit BC"
- "TNPSC Group 4 ku en age eligible aa?"
- "மிடில் ஸ்கூல் முடிச்சிருக்கேன், Group 4 எழுதலாமா?"
- The user sends a TNPSC notification PDF and asks if they can apply.

## What you need

The notification PDF or its text, the user's date of birth, community, highest qualification and any special category (for example ex-servicemen or differently abled).
If the user has no notification, ask the exam name and fetch it as in step 1.

## Steps

1. Find the notification for the exam on https://www.tnpsc.gov.in (notices are PDFs; there is no API). If the page will not load, ask the user to send the PDF.
2. Read the sections on age limit, educational qualification and any other conditions. Copy the exact figures and the cut-off date for counting age from the notification.
3. Work out the user's age on that date from the date of birth. Apply the community relaxation only as the notification states it for the user's community.
4. Compare qualification and other conditions item by item and list each as met, not met or check.
5. If the notification is silent or unclear, say so and tell the user to check the notification or contact TNPSC through the site. Do not guess the rules from earlier years.

## Privacy

Do not keep the user's login details, OTPs, ID numbers or phone numbers.
Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Reply in the user's language, short.
First line: eligible, not eligible or needs a check, with the age on the cut-off date. Then the reason in one line each.

## Sources

https://www.tnpsc.gov.in/
