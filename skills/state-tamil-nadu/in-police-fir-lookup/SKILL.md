---
name: in-police-fir-lookup
description: Track a Tamil Nadu Police petition (CSR) status or view and download an FIR on the citizen portal (CSR status, FIR download, complaint status).
homepage: https://eservices.tnpolice.gov.in
metadata:
  {
    "openclaw": { "emoji": "🚔", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-tamil-nadu",
        "access": "browser_login",
        "languages": ["ta", "en"],
        "users": ["everyone"],
        "evidence": "https://eservices.tnpolice.gov.in",
        "checked": "2026-12-19",
      },
  }
---

# Police petition and FIR status

## When to use

- "Complaint status enna?"
- "என் புகாரின் நிலை என்ன"
- "FIR download panna veenum"

## What you need

The petition or CSR number or FIR number, the police station and year, and the user's login on the citizen portal.

## Steps

1. Open https://eservices.tnpolice.gov.in in the OpenClaw browser. If the page does not load, is down, or looks different from this description, tell the user, share the link, and ask them to check the official page later; do not guess its contents. The Citizen Portal covers petition status and FIR view or download. There is no API.
2. Ask the user to log in themselves. If a captcha appears, ask the user to type it themselves. If an OTP is sent to the user's phone, ask the user to type it or send it in chat for this one use; never reuse it.
3. Open petition status or FIR view. Enter the number, station and year as the user gave.
4. Read the status, date and any officer remark. For an FIR, save the file only if the user asks and say where it is saved.
5. Do not interpret legal consequences; for advice, point the user to a lawyer or the police station.
6. If the record is not found, ask the user to check the number, station and year.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep OTPs, captcha text or uploaded document contents after the task.

## Reply

Reply in Tamil or English as the user writes. First line: the status. Then the next action.

## Sources

https://eservices.tnpolice.gov.in
