# Eval runs, 2026-12-30

108 logs, three runs per draft per arm. Results are in [`PROOF.md`](../../../PROOF.md).

- `larger-0.2.0/`, `larger-0.3.0/`, `smaller-0.2.0/`, `smaller-0.3.0/`: `skill-*.md` logs from two models of different sizes, with each version of the skill installed.
- `larger-0.3.0/base-*.md`: the plain prompt in `../../baseline-prompt.txt`, larger model, no skill installed.
- `traces.csv`: for each log, the pages it cited, how many of them the agent requested, seconds, and words.

Each run was a fresh Claude Code session in a folder holding only the draft and its companion files. The skill arm's prompt was `/fact-check <draft>.md`, plus the companion file names. Allowed tools were web search, web fetch, file read, shell, skills and subagents. The installed skill had no `evals/` folder, and no trace shows a run reading an answer key.

The logs are model output, kept as evidence. Their source URLs were not re-checked.
