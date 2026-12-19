---
name: in-maid-wage-calculator
description: Suggest a fair monthly wage for domestic help by tasks, city and hours and note the minimum wage (maid salary, bartan jhadu pocha, kamwali, minimum wage)
homepage: https://labour.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🧮" },
    "india":
      {
        "area": "local-environment",
        "access": "document",
        "languages": ["hi", "en"],
        "users": ["domestic workers", "urban households"],
        "evidence": "https://labour.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Fair wage for domestic help

## When to use

- "bartan jhadu pocha ka kitna dein?"
- "What is a fair salary for a cook working 4 hours in Mumbai?"
- "Domestic worker ka minimum wage kya hai?"

## What you need

The city and state, the tasks, hours per day and days per week, and what the user pays now.

## Steps

1. Ask for the tasks, hours and days.
2. Ask the user what other households nearby pay for the same tasks; there is no open API for city rates, so use their figures.
3. Look up the state minimum wage notification for domestic workers or the nearest scheduled employment through https://labour.gov.in/ and the state labour department page. Quote the notice, not memory.
4. Calculate a monthly range from the tasks and hours, and compare with the minimum wage pro-rated for the hours.
5. Also mention paid leave, an annual bonus and a festival gift as common practice and say they are for the user to decide.
6. If the minimum wage cannot be found, say so and link the page.

## Privacy

Do not keep the worker's name or the user's address after the answer.

## Reply

Reply in the user's language.
First line: a monthly range and the minimum wage if found.
Then the working.

## Sources

https://labour.gov.in/
