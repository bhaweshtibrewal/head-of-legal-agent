# Public document set for a small SaaS

Each document must describe what the product really does today. Read the product (code, settings, live pages) before
you change a word.

| Document | Must reflect from the product | Release-check question that touches it |
|---|---|---|
| Terms of service | Plans, payment and refund rules, account closing, service limits, the governing law chosen | Does this release change what users pay, get or can do? |
| Privacy notice | Every kind of personal data collected, why, where it is stored, how long, every vendor that receives it | Does this release collect new data, add a vendor or move data to a new region? |
| Acceptable use policy | What users may not do with the product, how breaches are handled | Does this release add a feature that can be misused (uploads, messaging, automation)? |
| Data processing terms | The roles (who controls, who processes), security measures, breach notice timing, deletion at the end | Does this release change security measures or how customer data is processed? |
| Subprocessor list | Each vendor that touches customer data, by its legal entity name, its purpose and region | Does this release add, drop or move a vendor? |
| Cookie notice | Every cookie and tracker on the site and app, its purpose and whether consent is asked first | Does this release add a script, pixel or cookie? |
| Security contact | A working address or page for vulnerability reports and how fast you reply | Did the contact route or reply time change? |

## Rules

- One owner per document. Engineering ships the text. You own the words.
- Each document shows a version label and an effective date.
- A change that needs notice follows Workflow 2 in `SKILL.md`.
- Keep the last published copy of each document with its date as proof.
