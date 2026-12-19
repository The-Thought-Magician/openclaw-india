---
name: in-drug-interaction
description: Read prescriptions and strips and flag combinations to ask a doctor or pharmacist about (dawai ek saath, drug interaction, BP ki goli, OTC, food).
homepage: https://cdsco.gov.in/opencms/opencms/en/Latest-Alerts
metadata:
  {
    "openclaw": { "emoji": "💊" },
    "india":
      {
        "area": "medicines-diagnostics",
        "access": "document",
        "languages": ["hi", "en"],
        "users": ["caregivers", "elders", "families"],
        "evidence": "https://cdsco.gov.in/opencms/opencms/en/Latest-Alerts",
        "checked": "2026-12-19",
      },
  }
---

# Can I take these together?

## When to use

- "BP ki goli ke saath ye le sakte hain?"
- "Can I take ibuprofen with my diabetes medicine?"
- "Papa ki saari dawaiyan ek saath theek hain?"

## What you need

Every medicine the person takes (prescription, OTC, ayurvedic, supplements), with strengths, and photos of the strips or prescription. Ask for any other condition or pregnancy.

## Steps

1. Read each medicine from the prescription or strip and list its generic ingredient as printed on it.
2. No official Indian interaction database is available in this skill, and the NIH RxNav interaction service was discontinued in 2024. Do not claim a complete check.
3. Mention only well-known cautions in plain words, for example that two medicines with the same ingredient add up, and that some pain killers can affect BP and kidney medicines. Mark each as "ask the pharmacist".
4. Never say a combination is safe. Say "no concern known to me, but a pharmacist or doctor must check".
5. Tell the user to take the full list to the pharmacist or the prescribing doctor, and to include supplements and herbal medicines.
6. Link the CDSCO page for drug safety alerts and say to check it.
7. Do not give a diagnosis, dose or treatment decision. Explain what the document or official guidance says and send the user to a doctor or pharmacist for decisions.

## Privacy

Do not keep prescription photos or names. Keep only the medicine list if the user asks.

## Reply

Reply in the user's language. First line: "Please check these with your doctor or pharmacist", then the pairs to ask about and why, in one line each.

## Sources

https://cdsco.gov.in/opencms/opencms/en/Latest-Alerts
