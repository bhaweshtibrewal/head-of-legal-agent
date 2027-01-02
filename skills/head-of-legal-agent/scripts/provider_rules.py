#!/usr/bin/env python3
"""Which rules of your AI providers does your product break, and what must your pages say?

  provider_rules.py check --uses gemini,openai [--free gemini] [--eu-users yes] [--minors no] [--personal yes]
                          [--chatbot yes] [--high-stakes no|medical|other] [--trains-model no] [--resells no]
      STOP (your answer breaks a rule), DO (before launch), KNOW, and OPEN: rules that hang on an answer you did not give.
  provider_rules.py pages [--uses gemini]            the official pages behind the rules, with their links
  provider_rules.py verify --page gemini-terms FILE  is each quoted sentence still in the page you saved as text?

The rules are quotes from the providers' own terms, kept in ai-provider-rules.json with the date they were read.
It does NOT see: your code, a contract you signed, a law and rules in pages that are not listed.
General information, not legal advice. Standard library only, no network.
Exit code: 0 nothing to stop or do, 1 something to stop, do or answer, 2 bad input or nothing checked.
"""
import argparse
import datetime
import html
import json
import pathlib
import re
import sys

DATA = pathlib.Path(__file__).with_name("ai-provider-rules.json")
STALE_DAYS = 90
YES, NO = {"yes", "y", "true", "1", "x"}, {"no", "n", "false", "0"}
QUESTIONS = {
    "free": "do you call {p} on its free plan or free quota?",
    "eu_users": "do you have users in the EEA, Switzerland or the UK?",
    "minors": "are people under 18 likely to use it?",
    "personal": "can users type personal or confidential things into it?",
    "chatbot": "does the AI talk directly with users or customers?",
    "high_stakes": "does it advise or decide on health (medical) or on money, work, housing or legal matters (other)?",
    "trains_model": "do you train a model on what it writes?",
    "resells": "do you resell access to the model itself?",
}


def die(message):
    print("provider_rules: " + message, file=sys.stderr)
    sys.exit(2)


def names(text, known, flag):
    out = []
    for name in re.split(r"[,\s]+", text.strip().lower()):
        if name and name not in known:
            die(f"{flag}: no rules for '{name}'. Known: {', '.join(sorted(known))}. For any other provider read its terms.")
        if name and name not in out:
            out.append(name)
    return out


def yes_no(value, flag):
    if value is None:
        return None
    v = value.strip().lower()
    if v in YES:
        return "yes"
    if v in NO:
        return "no"
    die(f"{flag}: '{value}' is not yes or no")


def fold(text):
    swaps = {0x2018: "'", 0x2019: "'", 0x201C: '"', 0x201D: '"', 0x2014: "-", 0x2013: "-", 0x2011: "-", 0xA0: " ",
             0x200B: "", ord("*"): ""}
    text = text.translate(swaps)
    return re.sub(r'\s+|(?<=\()\s|(?<=")\s', " ", text).replace('" ', '"').replace(' "', '"').casefold()


def present(quote, text):
    """The sentence stands in the text. [...] in a quote is a gap of up to 200 characters."""
    parts = [re.escape(fold(p).strip()) for p in quote.split("[...]")]
    return re.search(r".{0,200}?".join(parts), text) is not None


def judge(rule, facts):
    """'hit', 'miss' or the list of facts nobody answered."""
    unknown = []
    for key, want in rule["when"].items():
        got = facts.get(key)
        if got is None:
            unknown.append(key)
        elif got not in (want if isinstance(want, list) else [want]):
            return "miss"
    return unknown or "hit"


def cmd_check(args, data):
    known = {r["provider"] for r in data["rules"]}
    uses = names(args.uses, known, "--uses")
    if not uses:
        die("--uses is empty: name at least one provider")
    free = None if args.free is None else ([] if args.free.strip().lower() in NO | {"none"} else names(args.free, known, "--free"))
    if free and set(free) - set(uses):
        die(f"--free names {', '.join(sorted(set(free) - set(uses)))}, which is not in --uses")
    stakes = args.high_stakes.strip().lower() if args.high_stakes else None
    if stakes not in (None, "medical", "other") and stakes not in NO:
        die(f"--high-stakes: '{args.high_stakes}' is not no, medical or other")
    base = {k: yes_no(getattr(args, k), "--" + k.replace("_", "-"))
            for k in ("eu_users", "minors", "personal", "chatbot", "trains_model", "resells")}
    base["high_stakes"] = "no" if stakes in NO else stakes
    found, asked, checked = {"STOP": [], "DO": [], "KNOW": []}, {}, 0
    for rule in data["rules"]:
        if rule["provider"] not in uses:
            continue
        checked += 1
        facts = dict(base, free=None if free is None else ("yes" if rule["provider"] in free else "no"))
        verdict = judge(rule, facts)
        if verdict == "hit":
            found[rule["level"]].append(rule)
        elif verdict != "miss" and rule["level"] != "KNOW":
            for key in verdict:
                asked.setdefault((key, rule["provider"] if key == "free" else ""), []).append(rule)
    for level, title in (("STOP", "STOP: your answers break these rules"), ("DO", "DO before launch"), ("KNOW", "KNOW")):
        if not found[level]:
            continue
        print(title)
        for rule in found[level]:
            print(f"  {rule['provider']}: {rule['rule']}" + (f" [wording {rule['write']}]" if rule["write"] else ""))
            if level != "KNOW" or args.quotes:
                print(f"      \"{rule['quote']}\"")
                print(f"      {data['pages'][rule['page']]['url']}")
        print()
    if asked:
        print("OPEN: answer these, a rule hangs on each")
        for (key, provider), rules in asked.items():
            worst = "STOP" if any(r["level"] == "STOP" for r in rules) else "DO"
            who = ", ".join(sorted({r["provider"] for r in rules}))
            print(f"  --{key.replace('_', '-')}: {QUESTIONS[key].format(p=provider)} (could be {worst}: {who})")
        print()
    age = (args.today - datetime.date.fromisoformat(data["read_on"])).days
    print(f"{checked} rules of {len(uses)} provider(s) checked: {len(found['STOP'])} stop, {len(found['DO'])} to do, "
          f"{len(asked)} open. Terms read on {data['read_on']}.")
    if age > STALE_DAYS:
        print(f"READ AGAIN: that is {age} days ago. Run 'pages', save each page as text and run 'verify' before you rely on it.")
    return 1 if found["STOP"] or found["DO"] or asked else 0


def cmd_pages(args, data):
    known = {r["provider"] for r in data["rules"]}
    uses = names(args.uses, known, "--uses") if args.uses else sorted(known)
    for key in dict.fromkeys(r["page"] for r in data["rules"] if r["provider"] in uses):
        page = data["pages"][key]
        print(f"{key:<17} {page['url']}  (in force since {page['effective'] or 'not stated on the page'}, read {data['read_on']})")
    return 0


def cmd_verify(args, data):
    if args.page not in data["pages"]:
        die(f"--page: no page '{args.page}'. Run 'pages' for the names.")
    try:
        raw = pathlib.Path(args.file).read_bytes()
        text = raw.decode("utf-16" if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else "utf-8-sig")
    except (OSError, UnicodeDecodeError) as exc:
        die(f"cannot read {args.file} as text ({type(exc).__name__}). Open the page, copy all of it and save it as .txt")
    text = fold(html.unescape(re.sub(r"<[^>]+>", " ", text)))
    if len(text.split()) < 200:
        die(f"{args.file} has {len(text.split())} words. That is not the whole page, so nothing was checked.")
    gone = 0
    quotes = {r["quote"]: r["rule"] for r in data["rules"] if r["page"] == args.page}
    for quote, rule in quotes.items():
        ok = present(quote, text)
        gone += not ok
        print(f"{'STILL THERE' if ok else 'NOT FOUND  '}  {rule}" + ("" if ok else f"\n      looked for: \"{quote}\""))
    print(f"{len(quotes)} sentence(s) looked for, {gone} not found." + (" Read the page: the rule may have changed or moved." if gone else ""))
    return 1 if gone else 0


def day(value):
    try:
        return datetime.date.fromisoformat(value)
    except ValueError:
        raise argparse.ArgumentTypeError(f"'{value}' is not a date like 2026-12-31")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check")
    c.add_argument("--uses", required=True)
    c.add_argument("--free")
    for flag in ("--eu-users", "--minors", "--personal", "--chatbot", "--high-stakes", "--trains-model", "--resells"):
        c.add_argument(flag)
    c.add_argument("--quotes", action="store_true", help="also print the quotes under KNOW")
    c.add_argument("--today", type=day, default=datetime.date.today())
    p = sub.add_parser("pages")
    p.add_argument("--uses", default="")
    v = sub.add_parser("verify")
    v.add_argument("--page", required=True)
    v.add_argument("file")
    args = ap.parse_args(argv)
    data = json.loads(DATA.read_text(encoding="utf-8"))
    return {"check": cmd_check, "pages": cmd_pages, "verify": cmd_verify}[args.cmd](args, data)


if __name__ == "__main__":
    sys.exit(main())
