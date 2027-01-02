import contextlib
import importlib.util
import io
import json
import pathlib
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1] / "skills/head-of-legal-agent"
spec = importlib.util.spec_from_file_location("provider_rules", ROOT / "scripts/provider_rules.py")
pr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pr)
DATA = json.loads(pr.DATA.read_text(encoding="utf-8"))
NO = "--eu-users no --personal no --minors no --chatbot no --high-stakes no --trains-model no --resells no --today 2026-12-31".split()


def run(*argv):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        try:
            code = pr.main(list(argv))
        except SystemExit as exc:
            code = exc.code
    return code, out.getvalue() + err.getvalue()


def saved(text, encoding="utf-8"):
    f = tempfile.NamedTemporaryFile("wb", suffix=".txt", delete=False)
    f.write(text.encode(encoding))
    f.close()
    return f.name


def test_every_rule_is_complete():
    for r in DATA["rules"]:
        assert r["page"] in DATA["pages"] and r["quote"] and r["rule"] and r["level"] in ("STOP", "DO", "KNOW"), r
        assert set(r["when"]) <= set(pr.QUESTIONS), r
        assert DATA["pages"][r["page"]]["url"].startswith("https://")
        assert not (r["level"] == "STOP" and not r["when"]), "a STOP needs an answer that sets it off"


def test_wording_exists():
    text = (ROOT / "references/ai-provider-rules.md").read_text(encoding="utf-8")
    for r in DATA["rules"]:
        assert not r["write"] or f"**{r['write']}," in text, r["write"]


def test_free_gemini_with_eu_users_stops():
    code, out = run("check", "--uses", "Gemini, openai", "--free", "gemini", *NO[2:], "--eu-users", "YES")
    assert code == 1 and "STOP" in out and "Turn on billing first" in out and "14 rules of 2" in out


def test_paid_gemini_with_eu_users_does_not_stop():
    code, out = run("check", "--uses", "gemini", "--free", "none", *NO[2:], "--eu-users", "yes")
    assert "0 stop" in out and "0 open" in out and code == 1  # the privacy page is still to do


def test_missing_answers_are_open_not_fine():
    code, out = run("check", "--uses", "anthropic")
    assert code == 1 and "OPEN" in out and "--chatbot" in out and "--trains-model" in out


def test_free_unknown_is_asked_per_provider():
    out = run("check", "--uses", "elevenlabs,gemini", *NO[2:], "--eu-users", "yes")[1]
    assert "do you call elevenlabs on its free plan" in out and "do you call gemini on its free plan" in out


def test_known_miss_is_not_asked():
    out = run("check", "--uses", "gemini", *NO)[1]
    assert "--free" not in out  # no EU users and nothing personal: the free quota sets nothing off


def test_bad_input_stops():
    assert run("check", "--uses", "")[0] == 2
    assert run("check", "--uses", "nobody")[0] == 2
    assert run("check", "--uses", "openai", "--free", "gemini")[0] == 2
    assert run("check", "--uses", "openai", "--minors", "maybe")[0] == 2
    assert run("check", "--uses", "openai", "--high-stakes", "yes")[0] == 2


def test_old_terms_are_flagged():
    assert "READ AGAIN" in run("check", "--uses", "openai", *NO[:-1], "2027-06-01")[1]
    assert "READ AGAIN" not in run("check", "--uses", "openai", *NO)[1]


def test_verify_finds_and_misses():
    quotes = [r["quote"] for r in DATA["rules"] if r["page"] == "anthropic-comm"]
    curly = "\n".join(q.replace("[...]", "some, more, words").replace("'", chr(0x2019)).replace(" ", "\n", 3) for q in quotes) + " word" * 300
    for enc in ("utf-8", "utf-8-sig", "utf-16"):
        assert run("verify", "--page", "anthropic-comm", saved(curly, enc))[0] == 0
    code, out = run("verify", "--page", "anthropic-comm", saved("word " * 300))
    assert code == 1 and "NOT FOUND" in out and "STILL THERE" not in out


def test_verify_never_passes_on_a_stub():
    assert run("verify", "--page", "anthropic-comm", saved(""))[0] == 2
    assert run("verify", "--page", "anthropic-comm", saved("Please enable JavaScript"))[0] == 2
    assert run("verify", "--page", "anthropic-comm", "no-such-file.txt")[0] == 2
    assert run("verify", "--page", "nothing", saved("x"))[0] == 2


# Found in the script sweep of 2 January 2027. This failed before v0.5.3.
def test_a_page_saved_as_html_is_read_as_its_words():
    quotes = [r["quote"] for r in DATA["rules"] if r["page"] == "openai-services"]
    assert any("'" in q for q in quotes)
    page = "<p>" + "</p><p>".join(q.replace("&", "&amp;").replace("'", "&#x27;").replace(" ", "&nbsp;", 1).replace("[...]", "x") for q in quotes) + "</p>" + " word" * 300
    code, out = run("verify", "--page", "openai-services", saved(page))
    assert code == 0, out
