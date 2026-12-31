# Worked example 1: a small app on two AI providers

Invented company. The provider rules are real quotes, read on 31 December 2026.

Letterfox is one person in Lisbon. Her app writes replies to customer emails. It calls Gemini on the free quota for short texts and
OpenAI for long ones. Users are mostly in Portugal and Spain and paste their customers' emails.

She says: "We are on Gemini and OpenAI. Anything legal before launch?" The code shows both keys and no billing account.

```text
$ python3 scripts/provider_rules.py check --uses gemini,openai --free gemini --eu-users yes --personal yes \
    --minors no --chatbot no --high-stakes no --trains-model no --resells no
STOP: your answers break these rules
  gemini: The free quota may not serve users in the EEA, Switzerland or the UK. Turn on billing first.
  gemini: No personal or confidential data through the free quota. People may read it.
DO before launch
  openai: Your privacy page names OpenAI and the logs it keeps for up to 30 days. [wording W3]
  gemini: Your privacy page names Google and the 55 days it keeps data to catch abuse. [wording W3]
14 rules of 2 provider(s) checked: 2 stop, 2 to do, 0 open. Terms read on 2026-12-31.
```

Shortened: the script also prints each quote and its link, and what is good to know.

| Option | Risk |
|---|---|
| **1. Turn on billing for Gemini today. Recommended.** | It costs money per call from the first day |
| 2. Send everything to OpenAI and drop Gemini | One provider: if it is down, the app is down |
| 3. Launch as it is | Breaks two written rules, and customers' emails can be read by reviewers |

What would change the pick: a contract with Google that says otherwise. She picks 1 and pastes W3 twice into her privacy page, with
30 and 55 days. No lawyer has checked it. The data protection side goes to one, because her users' customers are people in the EU.

```text
31 Dec 2026: May we launch on the free Gemini quota? Decided: option 1, billing on first. By: the founder, "turn it on now". Source: https://ai.google.dev/gemini-api/terms. Lawyer: none.
```

# Worked example 2: moving the database to a new region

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
