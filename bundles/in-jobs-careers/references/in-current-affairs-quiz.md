---
name: in-current-affairs-quiz
description: Give short daily current affairs from PIB and practice MCQs in Hindi or English (current affairs, GK quiz, PIB, aaj ka current affairs).
homepage: https://pib.gov.in/
metadata:
  {
    "openclaw": {
      "emoji": "📰"
    },
    "india": {
      "area": "jobs-careers",
      "access": "public_page",
      "languages": [
        "hi",
        "en"
      ],
      "users": [
        "students"
      ],
      "evidence": "https://upsc.gov.in/examinations/active-examinations",
      "checked": "2026-12-19"
    }
  }
---

# Daily current affairs and quiz

## When to use

- "aaj ka current affairs"
- "10 GK sawal do"
- "Give me 5 MCQs on this week's news"

## What you need

The language (Hindi or English), the number of questions and the exam level. Default: 5 items and 5 MCQs.

## Steps

1. Open https://pib.gov.in/ and read the latest press releases with `web_fetch`. A feed or RSS page may exist but was not verified; if the user wants a feed, check the PIB site for it. Also see https://www.employmentnews.gov.in/.
2. Pick 5 items that matter for exams: government schemes, policy decisions, appointments, reports, agreements. Give the date of each release.
3. Summarise each item in 1 or 2 lines. Do not add facts that the release does not state.
4. Write MCQs from those items only: a question, 4 options, and the answer with a line of explanation. Give the answers after the user tries, if they asked for a quiz.
5. If PIB is down or returns nothing new, say so and do not fill in from memory.
6. If the user asks for an exam-specific list, say it comes from government releases, not an exam syllabus.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back. Keep nothing about the user.

## Reply

Reply in the user's language, short. Give the items numbered with dates, then the MCQs. Ask if they want answers or a longer quiz.

## Sources

https://pib.gov.in/
https://www.employmentnews.gov.in/
https://upsc.gov.in/examinations/active-examinations
