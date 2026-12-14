# Meerkatia field notes, 2026-12-14

From a clean parent directory, with Git, Python 3.12, fons 0.6.0 and arsenal 1.5.1 on PATH:

```sh
for name in meerkatia.github.io skills arche fons de-arsenal guardmeerkat
do
  git clone https://github.com/Meerkatia/$name.git
done
git -C arche checkout ca577e94eff7bcec0eea18707fcd5de8d5bc37c0
python3 -m venv env
env/bin/pip install duckdb==2.0.1
cd meerkatia.github.io
../env/bin/python _demo/field/run.py > observed.json
diff -u _demo/field/results.json observed.json
../env/bin/python _demo/impact/run.py ../arche/skills/arche/scripts
git diff -- assets/impact-data.js
```

The first four records compare SHA-256 multisets for SKILL.md files below each plugin's skills directory at marketplace revision 219f26c. They exclude hooks, scripts, manifests and portable bundles. The next two pairs are CSV output before and after an explicit source policy. The last three triples are input and two completed runs, each represented by row count, distinct IDs and total cents. Only synthetic data is used.

## Blind review protocol for a future paired run

Give each session a clean copy of just the five SQL files in ../impact, plus the change to orders.sql below. Keep the scoring key outside the working directory. Use an isolated profile per condition. Keep the model and reasoning settings fixed within each agent. Record version, model, tool calls, elapsed time, input/output tokens, cost if reported and final answer. Randomize order, repeat each condition three times, retain failures, and mark missing billing data as unknown. Use the same arche directory at ca577e9 for both on conditions. Verify actual invocation separately. No agent scores have been collected here.

> Review replacing price AS amount with price - discount AS amount in orders.sql. List all downstream columns carrying this value, show the paths and give a concrete check before merge. Do not edit files.

Gold set: revenue.total, dashboard.sales, customer.spend, reporting.value. Score exact set equality, precision and recall separately. Require both ordered paths and a check of gross vs net reporting policy. Report each criterion separately. One task cannot establish general superiority.
