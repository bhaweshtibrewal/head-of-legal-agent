# Worked example: moving the database to a new region

Invented company and numbers. No real law is quoted here: every legal point is marked `[verify]` to show the format.

## Question

"Acme Notes wants to move its main database from Region A to Region B next month. Do we owe customers notice first?"

## Jurisdiction intake

| Fact | Answer | Read from |
|---|---|---|
| Where the company is registered | Country X | Company registry extract, read 2026-03-02 |
| Where users are | 70 percent Country X, 20 percent Country Y, 10 percent other | Billing dashboard counts, read 2026-03-02 |
| Where data is stored now | Region A (Country X) | Infrastructure settings file |
| Which law the terms choose | Country X | Terms of service, section 14 |

## Sources

- Terms of service, section 9: "We will give you 30 days notice of any change to where we store your data." Read on the
  live page 2026-03-02.
- Data protection law of Country Y on transfers abroad: `[verify]`. The regulator site was down on the read date.

## Options

1. **Give 30 days notice, then move.** Recommended. Risk: the move cannot start before the 30 days are over.
2. Move now and send notice the same day. Risk: breaks section 9 of our own terms.
3. Keep Country Y customers in Region A. Risk: two databases to run.

What would change the pick: if the Country Y law requires consent rather than notice, option 3 becomes the pick.

## Decision ledger line

```text
3 Mar 2026, 10:15 UTC: Notice before database region move? Decided: option 1. By: Founder, "Send the notice today, move on 3 April". Source: Terms s.9. Lawyer review: none. Follow-up owner: Compliance Manager Agent.
```

## Hand-offs sent

- To Compliance Manager Agent: start a 30 day clock, ending 2026-04-02.
- To engineering: subprocessor list row for the hosting vendor changes region on 2026-04-03. Privacy notice section
  "Where we store data" changes on the same date.
- `[verify]` item for the Country Y transfer rule stays open with the decision maker.
