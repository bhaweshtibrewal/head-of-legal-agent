# Release legal check

Answer each question for the release. Any "yes" becomes a task with an owner before the release ships.

## Data

- [ ] Does it collect a new kind of personal data?
- [ ] Does data go to a new place, a new country or a new vendor?
- [ ] Does it change how long data is kept?
- [ ] Does a new vendor process customer personal data? If yes, check the notice your data terms promise before a
      new subprocessor starts.

If any is yes: the privacy notice, the data processing terms, the subprocessor list and the record of processing
may need to change.

## Rights and promises

- [ ] Does it change what users or their tools may do?
- [ ] Does it change a promise in the terms (uptime, support, refunds, limits)?
- [ ] Does it add a new acceptance step or a new tick box?

If any is yes: the terms of service or the acceptable use policy may need to change. Check the change clause for the
notice owed.

## Public claims

- [ ] Does any page, email or listing claim "secure", "private", "compliant" or a certification?
- [ ] Is each claim backed by evidence you could show today?

Remove or reword any claim without evidence.

## Output

```text
Release: <name>   Checked: <date>
Data: <no / yes: what, owner>
Rights and promises: <no / yes: what, owner>
Public claims: <no / yes: what, owner>
Blocks the release until done: <list or "none">
```

## Licences and public documents

- [ ] Does the release add or upgrade a dependency? Classify its licence with `references/open-source-licences.md`.
  Strong copyleft, network copyleft or no licence blocks the release until a human decides.
- [ ] Does any answer above touch a public document? Use the question column in `references/public-document-set.md`
  to find which one changes.
