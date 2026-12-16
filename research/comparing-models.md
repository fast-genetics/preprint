# Comparing AI models on a task: evidence from earlier work

*Written by Claude Fable 5.2 on 16 December 2026, from reading done on 15 December. Not checked
by a person.*

The plan of our own experiment is in
[issue 105](https://github.com/fast-genetics/skills/issues/105) and is not repeated here. This
note holds the evidence behind some of its choices.

## What it comes down to

1. One run per model is not a comparison: success and cost change from run to run.
2. The program that runs the model (Claude Code, Codex and others) affects the cost, so report
   "model and program".
3. More tokens do not reliably give a better result. Show cost and quality side by side.
4. Agents take shortcuts. Hide the tests, block the web and read the logs.

## Evidence

| Source | Found | How much was read |
|---|---|---|
| [On Randomness in Agentic Evals](https://arxiv.org/abs/2602.07150) | The success rate of a single run moved by 2.2 to 6.0 percentage points depending on which run was picked. About 9 runs per agent are needed to detect a difference of 2 points when the standard deviation is 1.5 | most of the text; the rest as a machine summary |
| [How Do AI Agents Spend Your Money?](https://arxiv.org/abs/2604.22750) | The most expensive run of a task typically used twice the tokens of the cheapest. Higher use did not guarantee higher accuracy | abstract directly; details as a machine summary |
| [Identical Runs, Different Results](https://arxiv.org/abs/2609.33812) | Cost differed more than twentyfold between two agent programs on the same model. In that setting 39 to 113 runs per condition were needed to separate agents | abstract and introduction; the rest as a machine summary |
| [What Does a Harness Buy? Tokens, Mostly](https://arxiv.org/abs/2610.04433) | Averaged over seven models, three agent programs did not differ in success. They differed most in tokens per task | partly as a machine summary |
| [Holistic Agent Leaderboard](https://arxiv.org/abs/2510.11977) | Agents searched for the answers online and wrote expected values into the code. More reasoning effort did not help in 21 of 36 comparisons | first part directly; the rest as a machine summary |
| [Porting a C library to Rust with several models](https://doi.org/10.3390/fi18090471) | Five models ported one library of about 3,200 lines. One attempt cost about 3 US dollars. All but one model had a single run, so the ranking is weak evidence | partly as a machine summary |
| [From GPU to TPU with Coding Agents](https://arxiv.org/abs/2610.34422) | One model, ten projects, 2 to 23 US dollars per project. 53 of 70 attempts to run the code failed, and about half of the failures gave no error message | partly as a machine summary |

## Measuring tokens, cost and time

**Claude Code.** `claude -p --output-format json` was tried with version 2.1.347. The result has
the total cost, the time spent waiting for the model, and for each model the input, output, cache
read and cache write tokens. It also counts the helper agents that were started. Whether their
tokens are in the totals was not tested. According to the
[documentation](https://code.claude.com/docs/en/costs) the cost is an estimate from list prices,
and the total of a resumed conversation includes its earlier runs.

**Codex.** `codex exec --json` writes its events as it runs. What they say about tokens was not
tested.

**[Harbor](https://github.com/harbor-framework/harbor)** runs both. According to its
documentation it adds the tests after the agent has finished, can block the network or allow
chosen addresses, repeats a task, sets time limits, and shows score, cost, tokens and time for
each run. It was not tried.

## Still open

- Are the tokens of helper agents included in the totals, in each program?
- The numbers marked as a machine summary have to be read in the papers before they are cited.
