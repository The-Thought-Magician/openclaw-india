# Contributing

## Fix a skill

Portals move and forms change.
If a skill's steps no longer match the official page, edit its `SKILL.md`, update `metadata.india.checked` to the date you confirmed the page, and open a pull request with the link you checked.

## Add a skill

1. Pick the area folder under `skills/`, or a state folder for a state-only service.
2. Create `skills/<area>/in-<task>/SKILL.md`, following [docs/SKILL_STYLE.md](docs/SKILL_STYLE.md).
   Copy a skill with the same access route as a starting point.
3. Run the checks, and rebuild the ClawHub bundles with `python3 tools/bundle.py` after adding or changing a skill:

   ```bash
   python3 tools/validate.py
   python3 tools/bundle.py
   python3 -m unittest discover -s tests -q
   ```

4. Try it in OpenClaw:

   ```bash
   tools/install.sh --area <area>
   openclaw agent --message "<one of your example requests>"
   ```

5. Open a pull request that says what the skill does and links the official page and the evidence that people need it.

A pull request is accepted when:

- it is one concrete task, not a wrapper around a whole portal;
- every URL is an official or clearly reputable source, and no URL, fee, deadline or helpline number is made up;
- any skill that submits, books, pays, files, cancels or sends includes the `## Approval` section word for word;
- it never stores full Aadhaar, PAN, bank account or card numbers;
- it passes `tools/validate.py`.

Skills that scrape sites whose terms forbid it, bypass captchas, or move money without the user's explicit yes will not be merged.

## Generate skills from the catalog

`tools/generate.py` turns catalog entries (`catalog/catalog.json`) into `SKILL.md` drafts with Claude or any OpenAI-compatible model, validates them, and retries once with the errors.
Review every generated skill before opening a pull request; the validator checks structure, not whether the steps are right.
