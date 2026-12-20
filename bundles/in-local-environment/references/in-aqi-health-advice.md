---
name: in-aqi-health-advice
description: Tailor air-quality advice (mask, outdoor play, exercise) for children, elders, pregnant women and asthma patients (AQI health, pollution mask, bachche)
homepage: https://airquality.cpcb.gov.in/AQI_India/
metadata:
  {
    "openclaw": { "emoji": "😷" },
    "india":
      {
        "area": "local-environment",
        "access": "public_page",
        "languages": ["hi", "en"],
        "users": ["elders", "parents", "patients"],
        "evidence": "https://www.business-standard.com/india-news/delhi-pollution-crisis-cpcb-s-sameer-app-goes-silent-no-aqi-updates-125111001707_1.html",
        "checked": "2026-12-19",
      },
  }
---

# AQI health advice by profile

## When to use

- "bachche ko park bhejun aaj?"
- "Is it safe for my father with asthma to walk outside today?"
- "AQI 320 hai, mask pehnun?"

## What you need

Who the advice is for (child, elder, pregnant, asthma or heart patient, healthy adult), the city, and the AQI if the user already has it.

## Steps

1. If the user gave no AQI, get it with the `in-aqi-now` skill for their city.
2. Name the CPCB category for the number (Good, Satisfactory, Moderate, Poor, Very Poor, Severe). The CPCB site (cpcb.nic.in) was unreachable at the last check, so the category and health text come from the CPCB AQI page https://airquality.cpcb.gov.in/AQI_India/; ask the user to confirm there if the page cannot be opened.
3. Give plain general precautions for the profile: whether to go outside, outdoor play or exercise, windows, and a mask. Say a well-fitted N95 or equivalent mask is what helps against fine dust; cloth masks do not.
4. For pregnant women, children, heart or lung patients, say this is general information, not medical advice, and ask them to follow their doctor. If they have breathing trouble, chest pain or dizziness, tell them to see a doctor or call 112 now.
5. If the AQI cannot be read, say so and give the conservative advice for "Poor" until it is confirmed.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep health details like pregnancy or diagnoses.

## Reply

Answer in the user's language, short, key fact first.
First line: yes or no for the planned activity and the AQI category. Then one to three precautions. Add the doctor note.

## Sources

https://airquality.cpcb.gov.in/AQI_India/
