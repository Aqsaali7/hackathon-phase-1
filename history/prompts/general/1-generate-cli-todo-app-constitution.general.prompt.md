---
ID: 1
TITLE: Generate CLI Todo App Constitution
STAGE: general
DATE_ISO: 2026-01-02
SURFACE: agent
MODEL: Gemini
FEATURE: none
BRANCH: main
USER:
  COMMAND: Generate a Markdown constitution for a CLI-based Todo app. Rules: Spec-Driven Development, no manual coding, Python, file-based storage. Output only Markdown.
  LABELS: ["constitution", "setup"]
  LINKS:
    SPEC: null
    TICKET: null
    ADR: null
    PR: null
FILES_YAML:
  - "specs/constitution.md"
TESTS_YAML: []
PROMPT_TEXT: |
  Generate a Markdown constitution for a CLI-based Todo app.
  Rules: Spec-Driven Development, no manual coding, Python, file-based storage.
  Output only Markdown.
RESPONSE_TEXT: |
  Successfully created the constitution file at `specs/constitution.md`.
OUTCOME: "Constitution document successfully generated and stored."
EVALUATION: "The agent correctly interpreted the request and created a Markdown file with the specified content and rules."
---
