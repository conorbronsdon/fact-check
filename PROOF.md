# Proof: what the evals show so far

This page reports every scored eval run, both arms, including the drafts where the skill made no difference. Everything here comes from saved logs, so the scores reproduce without calling a model.

Reproduce it in one command, no dependencies:

```bash
for arm in base skill; do for d in tech-history leaders-promo episode-launch; do printf '%-5s %-15s ' $arm $d; python3 scripts/score_log.py evals/answers/$d.json evals/runs/2026-11-05/$arm-$d.md | head -1; done; done
for f in evals/runs/2026-12-30/*/*.md; do d=${f##*/}; d=${d#*-}; d=${d%-*}; printf '%s ' "${f#evals/runs/}"; python3 scripts/score_log.py evals/answers/$d.json $f | head -1; done
```

## Result (runs from 2026-11-05, one run per arm)

`base` is a plain prompt ("fact-check this, one row per claim, ✅/⚠️/❌"). The run author reports that `skill` used the same model with `SKILL.md` and that neither arm could read `evals/answers/`. The saved logs do not record model identity, full prompts or tool traces, so those execution details cannot be independently reconstructed from the logs. Future baseline runs use `evals/baseline-prompt.txt` with all six verdict labels; their results are not directly comparable to this historical three-label baseline.

| Draft | Arm | Planted errors caught | False alarms | Overclaims | Agreement with key | Verdicts with a source link |
|---|---|---:|---:|---:|---:|---:|
| `tech-history` | base | 5/5 | 0 | 0 | 1.0 | 1/9 |
| `tech-history` | skill | 5/5 | 0 | 0 | 1.0 | 9/9 |
| `leaders-promo` | base | 2/2 | 0 | 0 | 1.0 | 0/6 |
| `leaders-promo` | skill | 2/2 | 0 | 0 | 1.0 | 6/6 |
| `episode-launch` | base | 3/3 | 0 | 2 | 0.714 | 0/7 |
| `episode-launch` | skill | 3/3 | 0 | 0 | 1.0 | 3/7 |

### What the 2026-11-05 runs do and do not show

- **No lift on famous facts.** On `tech-history` and `leaders-promo` both arms caught every planted error with no false alarms. A strong model knows these facts. For these two drafts, the saved skill logs have a source URL for all 15 verdicts; the plain logs have one of 15. The historical plain prompt did not explicitly request a source URL, so this link-count difference is confounded by the prompt format and does not establish source quality.
- **The episode-launch logs differ in overclaims.** On `episode-launch`, the plain run marked two claims ✅ that only the guest's own words support. The skill run kept them ⚠️.
- **One run per arm is a direction, not a measurement.** No spread is reported because there is none to report. The 2026-12-30 runs below have three per arm.
- **The logs' source URLs were not re-checked** after the run. A link counts as present, not as correct.

## Skill against a plain prompt (2026-12-30, three runs per arm)

`base` is `evals/baseline-prompt.txt`; `skill` is version 0.3.0. Both arms used the same model, with web search, page fetch and a shell, and had no access to the answer keys. Each cell is min / median / max.

| Draft | Arm | Planted errors caught | False alarms | Overclaims | Agreement with key | Cited pages requested (3 runs) | Seconds |
|---|---|---:|---:|---:|---:|---:|---:|
| `career-years` | base | 2 / 3 / 3 of 3 | 0 / 0 / 0 | 0 / 0 / 0 | 0.833 / 1 / 1 | 6 of 19 | 30 / 36 / 41 |
| `career-years` | skill | 3 / 3 / 3 of 3 | 0 / 0 / 0 | 0 / 0 / 0 | 1 / 1 / 1 | 39 of 39 | 61 / 75 / 77 |
| `funding-roundup` | base | 2 / 2 / 2 of 2 | 0 / 0 / 0 | 0 / 0 / 0 | 1 / 1 / 1 | 3 of 23 | 35 / 36 / 45 |
| `funding-roundup` | skill | 2 / 2 / 2 of 2 | 0 / 0 / 1 | 0 / 0 / 0 | 0.8 / 1 / 1 | 45 of 45 | 102 / 141 / 163 |
| `survey-stats` | base | 2 / 2 / 2 of 2 | 0 / 0 / 0 | 0 / 0 / 0 | 1 / 1 / 1 | 10 of 16 | 18 / 23 / 38 |
| `survey-stats` | skill | 2 / 2 / 2 of 2 | 0 / 0 / 0 | 0 / 0 / 0 | 1 / 1 / 1 | 28 of 28 | 61 / 67 / 116 |
| `episode-recap` | base | 4 / 4 / 4 of 4 | 0 / 0 / 1 | 0 / 0 / 0 | 0.875 / 1 / 1 | 3 of 9 | 21 / 22 / 41 |
| `episode-recap` | skill | 4 / 4 / 4 of 4 | 0 / 0 / 0 | 0 / 0 / 0 | 1 / 1 / 1 | 17 of 18 | 65 / 70 / 85 |

- **No lift in errors caught.** The plain prompt caught 32 of 33 and the skill 33 of 33. The one difference is a verdict of "inconsistent" where the key wants "incorrect". These drafts were built to separate the arms, and on this model they do not.
- **One false alarm each.** The skill's was on "founded by former OpenAI researchers", which it marked wrong because some founders were not researchers.
- **The skill opens what it cites.** It requested 129 of 130 cited pages; the plain prompt requested 22 of 67. It took two to four times as long.

## 0.3.0 against 0.2.0 (2026-12-30, eight drafts, three runs each)

Totals over 24 runs per cell. "Larger" and "smaller" are two models from the same family.

| | Larger, 0.2.0 | Larger, 0.3.0 | Smaller, 0.2.0 | Smaller, 0.3.0 |
|---|---:|---:|---:|---:|
| Planted errors caught, as scored | 72/75 | 75/75 | 69/75 | 74/75 |
| Planted errors caught, after reading the unmatched and split rows | 75/75 | 75/75 | 74/75 | 75/75 |
| Cited pages requested | 185/315 | 337/344 | 33/198 | 195/234 |
| Key claims with no row quoting the draft | 39/195 | 0/195 | 6/195 | 0/195 |
| Verdicts with a source link in the row | 124/195 | 161/195 | 116/195 | 153/195 |
| False alarms | 0 | 1 | 0 | 0 |
| Overclaims, as scored | 2 | 0 | 0 | 0 |
| Median seconds per run | 77.5 | 98.5 | 60.5 | 93 |
| Median words per log | 575 | 637.5 | 665 | 699 |

- **No measurable change in detection.** Nearly all of the scored gap is wording: the log caught the error in a row that did not quote the key's text. The one real miss in 96 runs is on the smaller model with 0.2.0: a line credited to the wrong speaker (`founder-note`), marked ⚠️. One miss is not a difference between versions.
- **What changed is whether the sources were read.** On the 22-claim draft, 0.2.0 requested 26 of 108 cited pages with the larger model and none of 66 with the smaller one. 0.3.0 requested 118 of 118 and 61 of 81.
- **It costs time.** Runs took about 27% longer on the larger model and 54% longer on the smaller one, and logs got longer.
- **The two overclaims are a scoring effect.** Those logs marked "she said it" ✅ and "it is true" 🏷️ in separate rows, and only the first quoted the draft.

How to read these numbers:

- "Requested" means the page's URL appears in one of the agent's page fetches or shell commands. It does not prove that the page loaded or was read. The larger model often fetched pages and looked up archive copies in one command, so its counts are upper bounds in both versions. The tool traces are not saved; the per-run counts are in `evals/runs/2026-12-30/traces.csv`.
- `score_log.py` changed with 0.3.0, and all the logs here were scored with the new version. It credits logs with extra columns or split rows that the old one misread.
- The same author (an AI agent) wrote the 0.3.0 rules, the four newest drafts and their keys, and read the unmatched rows. The source URLs in the logs were not re-checked.

## Not yet run

`deals-and-launches`, `borrowed-lines`, `founder-note` and `tools-history` have no baseline runs. `tech-history`, `leaders-promo` and `episode-launch` have one run per arm. `evals/README.md` ("Next runs") has the steps.
