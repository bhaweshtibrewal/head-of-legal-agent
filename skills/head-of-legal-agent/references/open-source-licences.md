# Open-source licences

Process, not legal advice. Read each licence text itself before you rely on a row below. Mark anything you could not
read `[verify]`.

## Classify every dependency

Get the dependency list from a scanner. Hand the scan itself to Security Engineer Agent (`security-engineer-agent`),
which owns dependency tooling. You judge the result.

| Class | Typical examples | What it asks of you |
|---|---|---|
| Permissive | MIT, BSD, Apache-2.0, ISC | Keep the copyright and licence text. Apache-2.0 also asks you to keep its NOTICE file and state changes. |
| Weak copyleft | LGPL, MPL-2.0, EPL | Changes to the covered files must be shared under the same licence. Linking from your own code is usually fine. Read the exact linking terms. |
| Strong copyleft | GPL-2.0, GPL-3.0 | If you distribute a binary that includes it, the whole combined work may need to be offered as source under the GPL. |
| Network copyleft | AGPL-3.0 | "if you modify the Program, your modified version must prominently offer all users interacting with it remotely through a computer network" the source ([section 13](https://www.gnu.org/licenses/agpl-3.0.txt), read 31 December 2026). An unmodified copy does not trigger this sentence. What counts as modified or as one program with yours is a question for a lawyer. SSPL is a different, wider licence: read it. |
| No licence | No licence file, "all rights reserved" | No permission to use. Ask the author or replace it. |

## What each way of shipping triggers

| You ship | Permissive | Weak copyleft | Strong copyleft | Network copyleft |
|---|---|---|---|---|
| A binary or app download | Attribution | Share changes to covered files | Source of the combined work may be owed | Same as strong |
| A hosted service (SaaS) | Attribution if any code reaches the user | Usually none for server code | Usually none for server code | Source owed to network users of a version you modified |
| A library others install | Attribution | Your users inherit the terms | Your users inherit the terms | Your users inherit the terms |

## Attribution steps

1. Keep one `THIRD_PARTY_NOTICES` file in the repo and in each shipped artifact.
2. For each dependency list the name, version, licence id and the copyright line.
3. Copy every upstream NOTICE file text into it for Apache-2.0 code.
4. Re-run the scan on every release. A new strong or network copyleft row is a release blocker until a human decides.

## Decision rule

- Permissive: allowed. Attribution only.
- Weak copyleft: allowed if you do not change the covered files, or if you will publish those changes.
- Strong or network copyleft, or no licence: write an opinion with options (replace it, isolate it, comply in full).
  The decision maker picks. A lawyer reviews before you ship.
