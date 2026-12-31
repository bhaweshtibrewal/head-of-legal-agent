# What your AI provider's terms make you do

You accepted these when you made the API key. Everything here comes from the providers' own pages, read on 31 December 2026. The
exact sentence and link for each cell: `scripts/provider_rules.py check --uses <provider> --quotes`. General information, not
legal advice: a signed contract with a provider goes first.

## The table

| Provider | Who owns the text | Trains on your data? | Kept | You must | You may not |
|---|---|---|---|---|---|
| [OpenAI API](https://openai.com/policies/services-agreement/) (in force 1 Jan 2026) | You | No, unless you opt in | Abuse logs up to 30 days | Parent's consent for minors. A person reviews high-stakes actions | Train a competing model on its output |
| [Anthropic API](https://www.anthropic.com/legal/commercial-terms) (17 Jun 2025, [usage policy](https://www.anthropic.com/legal/aup) 8 Dec 2026) | You | No | Usually 30 days, longer when flagged | A chatbot says it is AI. Tell users to check facts. A qualified person reviews high-risk advice | Build a competing product, train a rival model, resell without approval |
| [Gemini API, free quota](https://ai.google.dev/gemini-api/terms) (23 Mar 2026) | Google does not claim it | **Yes, and people may read it** | 55 days for abuse checks | Turn on billing before you serve users in the EEA, Switzerland or the UK | Send personal or confidential data. Serve under 18s. Give medical advice |
| Gemini API, billing on (same page) | Google does not claim it | No | 55 days for abuse checks | | Serve under 18s. Give medical advice. Build a competing model |
| [Mistral](https://legal.mistral.ai/terms/commercial-terms-of-service) (25 Sep 2026) | You | Depends on the product: some do until you opt out. Labs and preview models may anyway | Not read | Open the training switch. Parent's consent for minors | Put data of children under 13 in |
| [DeepSeek](https://cdn.deepseek.com/policies/en-US/deepseek-open-platform-terms-of-service.html) (29 Apr 2026) | You | Not stated in these terms: read its privacy policy | Not read | Say that AI wrote it and that it may be wrong. Cover your users' data in your own privacy page | Look like its partner |
| [OpenRouter](https://openrouter.ai/terms) (31 Aug 2026) | Depends on the model | Some models may | Depends on the model | Read the terms of every model you call | Resell model access |
| [Groq](https://console.groq.com/docs/legal/services-agreement) (22 Jun 2026) | You | Only used to run the service | Can be set to zero | | Use it for high risk activities |
| [ElevenLabs](https://elevenlabs.io/terms-of-use) (9 Oct 2026) | Read section 3 | **Yes, until you switch it off** | Not read | A paid plan for a business. Switch off "Data use" | Business use on the free plan. Under 18s |
| [Llama 3.3 weights](https://www.llama.com/llama3_3/license/) | You | You run it yourself | You decide | Show "Built with Llama", ship the licence | Go past 700 million monthly users without asking Meta |

Two things people get wrong. A free quota is not a small version of the paid one: other rules apply. And "we use a router" does
not help: the terms of the model behind it bind you too.

Developers who are themselves in the EEA, Switzerland or the UK get the paid data rules of Gemini on the free quota as well (same
page). The rule about serving users there still stands.

## Ready texts

Change the words in `<...>`. W1, W2 and W5 answer a provider's rule. W3 is what a privacy page normally says about a vendor, not a
sentence a provider asks for. Local law can ask for more.

- **W1, a chat that is AI.** Above the first message: "You are chatting with an AI assistant of <company>. Write 'human' to reach a
  person." Keep it visible, not only in the terms. Offer the person only if there is one.
- **W2, text that can be wrong.** Next to the result: "Written by AI. It can be wrong or out of date. Check facts before you rely on
  them."
- **W3, the privacy page.** "To answer you, we send what you type to <provider, legal name from its terms>. It processes the text for
  us and keeps it for up to <days from the table> days to find abuse. It does not use it to train its models." Drop the last
  sentence if the table says yes or "depends".
- **W4, age.** In the terms: "You must be 18 or older to use <product>." Then make it true: ask at sign-up. If minors are your users,
  change the provider or get a parent's consent. A sentence does not repair a children's product.
- **W5, a person in between.** In the result: "Prepared with AI and reviewed by <name, role> on <date>." Only if somebody really did.
- **W6, Llama.** In the footer or on the about page: "Built with Llama". In a file called `Notice` in what you ship: "Llama 3.3 is
  licensed under the Llama 3.3 Community License, Copyright © Meta Platforms, Inc. All Rights Reserved."

## A provider that is not listed

Open its commercial or API terms (not the consumer terms). Look for these seven places. Quote what you find, write "not found" for
the rest.

1. Output: "owns", "assign".  2. Training: "train" or "improve our services". Check if the free plan differs.
3. Retention: "retain", "days", often on a separate data page.  4. Restrictions: "compete", "resell", "benchmark".
5. Users: "age", "minor", "supported countries".  6. Disclosure: "notify", "disclose", "generated by".
7. High risk: in the usage policy, not in the terms.
