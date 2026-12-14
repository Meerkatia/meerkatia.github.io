# Ten small checks for four tools

Each check has a fixed expected output and two independent runs against that expectation. The 20 observations in results.json matched in two consecutive executions on Linux with Python 3.12.14 and SQLite 3.53.1. This sample cannot establish speed, cost, general accuracy or production safety.

From the directory containing this README, with Git, fons 0.6.0 and de-arsenal 1.5.1 on PATH, run in a fresh virtual environment:

```sh
python -m pip install sqlglot==30.40.0 duckdb==2.0.1 detect-secrets==1.5.0
git clone https://github.com/Meerkatia/arche.git
git -C arche checkout ca577e94eff7bcec0eea18707fcd5de8d5bc37c0
git clone https://github.com/Meerkatia/guardmeerkat.git
git -C guardmeerkat checkout b6d0de82fe663c5c194002b0e3154790f69d716e
python run.py > observed.json
diff -u results.json observed.json
```

- arche and SQLGlot trace three order fields to four report outputs. Only projected column dependencies count. Group membership changes are outside this test.
- fons and SQLite count rows, unique IDs and the total in cents on the same four CSV rows. No agent or model participates.
- de-arsenal runs the bundled cleanup pipeline twice. DuckDB reads the original CSV with DISTINCT both times. Compare IDs, names and cents. This tests repeat runs after success. Crash recovery and ZIP codes remain untested.
- guardmeerkat and detect-secrets each see one harmless setting and one generated dummy key in isolated folders. Score any finding per file. No real credentials or external verification.

The five views and generator in _demo/impact come from Meerkatia/meerkatia.github.io at 515a4c0. Run the wrapper above to generate files in temporary storage.
