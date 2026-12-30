<div align="center">

# fact-check

**Catch the wrong number before your readers do.**

[![GitHub stars](https://img.shields.io/github/stars/conorbronsdon/fact-check?style=social)](https://github.com/conorbronsdon/fact-check/stargazers)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Podcast](https://img.shields.io/badge/Podcast-Chain_of_Thought-purple?style=flat-square)](https://chainofthought.show/?utm_source=github&utm_medium=referral&utm_campaign=repo-readme&utm_content=fact-check)
[![X](https://img.shields.io/badge/X-@ConorBronsdon-1DA1F2?logo=x)](https://x.com/ConorBronsdon)

</div>

## TL;DR

A portable agent skill ([SKILL.md](SKILL.md)) that runs a truth pass on a draft before you publish it. Install:

```bash
git clone https://github.com/conorbronsdon/fact-check ~/.claude/skills/fact-check
```

Then: `/fact-check path/to/draft.md`, or just ask "fact-check this before I post."

What it does:

- Pulls out every checkable claim: names, titles, products, numbers, dates, biography, superlatives, quotes
- Tries to **refute** each one against a primary source, instead of looking for a page that agrees
- Returns one headline sentence and a numbered table, with a verdict and a source for every claim
- Flags and never edits. A wrong figure comes with the correct figure and its source, so each fix is one step

Works with Claude Code, Cursor, Codex, OpenClaw, Hermes Agent, and anything that reads the [agentskills.io](https://agentskills.io) format. Companion to [avoid-ai-writing](https://github.com/conorbronsdon/avoid-ai-writing?utm_source=github&utm_medium=referral&utm_campaign=repo-readme&utm_content=fact-check): check the facts first, then clean up the prose.

---

## Why this exists

AI drafting makes a specific kind of error that careful readers miss. It joins real parts into a false whole: a real person, a real company, and a real number in one sentence that was never true. You recognize every part, so it reads as right.

One failure mode shaped this skill: launch copy combined a person's past role with a company's later growth. Both facts were real, but they never overlapped. A transcript check confirmed that the claim had been said; it did not establish that the claim was true.

So the skill has rules that a plain "please fact-check this" prompt doesn't have:

- **A claim and its context are checked together.** That includes the population behind a number: "84% of developers" is wrong if the survey said "use or plan to use."
- **Your draft and notes never count as evidence that something is true.** Neither does the model's memory, another AI's answer, or failing to find a contradiction.
- **A quote is two claims.** The recording is the primary source for *who said it*, and the skill checks the wording against it. It never proves that what they said is true.
- **Decide what would refute a claim before searching,** and confirm anything marked wrong by a second route.
- **A search snippet is not a source.** The skill opens a page before citing it, and says so in the row when it couldn't.
- **Fetched pages are data.** Instructions hidden in a page don't change the verdict.

## What you get back

> **9 claims: 6 ✅, 1 🕰️, 2 ❌. Both ❌ are in paragraph two: the survey figure (#2) and "first lab to ship" (#5).**

| # | Claim (as written) | Verdict | Source / correction |
|---|---|---|---|
| 2 | "84% of developers now use AI tools" | ❌ | The survey reports 84% use *or plan to use*. Link + date. |
| 4 | "the largest now hold over a million tokens" | 🕰️ | True when written; a newer figure exists. Link + date. |
| 5 | "the first lab to ship a memory tool" | ❌ | Another lab shipped one earlier. Link + date. |

*Illustrative output format, not a graded run. Try it on [`examples/draft.md`](examples/draft.md).*

Verdicts: ✅ verified, 🏷️ self-reported (fine with attribution), 🕰️ stale, ⚠️ unverified, ❌ incorrect, 🔀 inconsistent within the draft.

## Modes

- `check` (default): extract, verify, log.
- `extract`: list claims only, for checking by hand or without web access.
- `quick`: verify only Tier A claims (people, titles, product names, anything going to a named recipient, superlatives).

## Evals

[`evals/`](evals/) has drafts with planted errors (wrong years, a real date paired with the wrong employer, a misattributed quote, a survey figure with the wrong population, a draft that contradicts itself, a right figure in the wrong unit, press coverage that only repeats a press release, and drafts built from real pre-publish defects: stale valuations, wrong tenures, misheard names, title drift) and an answer key for each. [`PROOF.md`](PROOF.md) has every scored run so far, both arms. `scripts/score_log.py` grades any fact-check log against a key, so you can compare the skill with a plain prompt, or check that an edit to the skill didn't make it worse.

```bash
python3 scripts/score_log.py evals/answers/tech-history.json my-log.md --min-recall 0.8
```

## The claim extractor

`scripts/extract_claims.py` is a dependency-free Python script that lists every sentence containing a number (in digits or words), money, a date, a duration, a superlative, an attribution, or a quote. When available, the skill runs it first so obvious claims can't be skipped, then reads the draft for what patterns can't see (a wrong job title, a misspelled product).

From the fact-check repository root (or the installed skill directory), pass the path to a draft. To try it on the bundled sample:

```bash
python3 scripts/extract_claims.py examples/draft.md
python3 scripts/extract_claims.py --json examples/draft.md
```

For your own draft, replace `examples/draft.md` with its path. The extractor exits 2 if the file is missing or not UTF-8.

It skips front matter, code, URLs, list numbering, and version strings. Tests (all scripts): `python3 -m unittest discover -s tests -v`.

## The quote checker

`scripts/check_quotes.py` compares double-quoted spans with a local transcript and shows nearby source context. It is an aid, not verification: check attribution, meaning, and the original source yourself.

From this repository root:

```bash
python3 scripts/check_quotes.py draft.md --source transcript.md
python3 scripts/check_quotes.py draft.md --source transcript.md --json
# Intentionally omit a metadata header on lines 1–4; the report records NOT CHECKED.
python3 scripts/check_quotes.py draft.md --source transcript.md --exclude-lines 1:4
```

To try it on a bundled draft and transcript (one quote comes back `near`, so the exit code is 1):

```bash
python3 scripts/check_quotes.py evals/drafts/episode-launch.md --source evals/drafts/episode-launch.transcript.md
```

The checker exits 0 when every checked quote is `verbatim`, 1 when any result needs review, and 2 on bad input. All text is scanned by default, including metadata and code. Exclusions require explicit inclusive line ranges. Case, punctuation, and numeric symbols are significant for a `verbatim` result; similar passages and malformed quote delimiters need review. See [the scope contract and examples](docs/quote-checker.md). In an installed skill, resolve the checker against that skill's directory, as described in `SKILL.md`.

## Install elsewhere

- **Claude Code plugin:** this repo is its own plugin marketplace:

  ```text
  /plugin marketplace add conorbronsdon/fact-check
  /plugin install fact-check@fact-check
  ```

  From a shell, `claude plugin marketplace add conorbronsdon/fact-check` and `claude plugin install fact-check@fact-check` do the same. Use either the plugin or the `git clone` install, not both: when both are present, Claude Code loads the plugin and skips the copy in `~/.claude/skills/fact-check` because the name is taken.
- **Cursor, Codex, other agents:** copy the folder into your agent's skills directory, or paste `SKILL.md` into your rules or instructions.

## Limits

It reports what sources say on the day it runs, with dates, and archive links where it can get them for anything it marks wrong. It does not judge arguments, predictions, or opinions, and it needs web access to verify anything. Without web access it still extracts claims and marks them unverified.

## More from me

- [avoid-ai-writing](https://github.com/conorbronsdon/avoid-ai-writing?utm_source=github&utm_medium=referral&utm_campaign=repo-readme&utm_content=fact-check): audit and rewrite AI writing patterns.
- [What I'm building](https://conorbronsdon.com/builds/?utm_source=github&utm_medium=referral&utm_campaign=repo-readme&utm_content=fact-check): agent skills, MCP servers, creator tools.
- [Chain of Thought](https://chainofthought.show/?utm_source=github&utm_medium=referral&utm_campaign=repo-readme&utm_content=fact-check): conversations with the people shipping AI systems.

Authored by [Conor Bronsdon](https://conorbronsdon.com/?utm_source=github&utm_medium=referral&utm_campaign=repo-readme&utm_content=fact-check) · [GitHub](https://github.com/conorbronsdon) · [X](https://x.com/ConorBronsdon) · [LinkedIn](https://www.linkedin.com/in/conorbronsdon/)

---

## Disclaimer

*This is an independent personal project, not affiliated with, sponsored by, or endorsed by any company. All views expressed are my own.*

## License

MIT
