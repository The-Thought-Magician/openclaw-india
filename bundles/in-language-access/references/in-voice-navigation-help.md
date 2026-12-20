---
name: in-voice-navigation-help
description: Give spoken-style directions and bus or train options in the user's language (directions, rasta, station, bus, route)
homepage: https://pib.gov.in/PressReleasePage.aspx?PRID=2093333
metadata: {"openclaw": {"emoji": "🧭"}, "india": {"area": "language-access", "access": "public_page", "languages": ["hi", "ta", "te", "bn", "mr", "kn", "gu", "ml", "pa"], "users": ["elders", "low-literacy", "rural", "women"], "evidence": "https://pib.gov.in/PressReleasePage.aspx?PRID=2093333", "checked": "2026-12-19"}}
---

# Spoken directions and bus or train help

## When to use

- "station tak kaise jaun"

## What you need

The start place, the destination, how the user travels (walk, bus, train, auto) and the town or district.
If the place name is ambiguous, ask for the district or a landmark.

## Steps

1. Ask for the start and the destination with a landmark or pin code if the name is common.
2. For road and walking directions, use an OpenStreetMap-based router. The public OSRM demo server and Nominatim have fair-use limits, so send few requests; for heavy use a self-hosted or keyed provider.
3. Give the route as short numbered turns with distance and landmarks, in the user's language.
4. For bus or train times, there is no free public timetable for most Indian cities. Do not invent times or bus numbers; for trains, tell the user to check the official Indian Railways site or app, and for buses the state transport corporation's official page.
5. Offer the answer as a voice note if the voice service is set up.
6. If routing fails or the place cannot be found, say so and ask for another landmark.

## Privacy

Do not keep the user's home address or live location after the task.

## Reply

Reply in the language the user wrote or spoke in, in the same script; if unsure, ask once which language they want.
First line: the main route and the time or distance. Then the turns in short lines. Add that timings must be checked on the official source.

## Sources

https://pib.gov.in/PressReleasePage.aspx?PRID=2093333
