# Terminal recordings

[Watch on the site](https://meerkatia.github.io/#terminal) · [한국어](https://meerkatia.github.io/ko/#terminal)

Bash ran in a real pseudo-terminal. A script typed the commands, recorded terminal output with timestamps and checked return codes. The GIFs replay that output with added color, a title bar, 100 ms timing resolution and a 3.6 s hold at the end. Longer sessions show extra scrollback. Use the matching [.cast files](../../assets/terminal) for original output and timing. PNGs show the final frames.

Claude Code 2.1.358 and Codex CLI 0.180.0 installed arche from Meerkatia/skills in temporary profiles. No agent prompts or inference calls are shown. The local runs use arche 1.12.0, fons 0.8.0, arsenal and libra 1.10.1 and guardmeerkat 1.1.0. The recorder sets ARCHE to the script directory of the Codex plugin. It initializes the csv-cleanup example before recording fons, unregisters the raw CSV before the pipeline recording, and uses fons to query the resulting Parquet files. The dashboard is synthetic. The scanner's exit code 1 is expected.

Four recordings use other samples. `fons-join` joins a generated CSV file and SQLite database. `resume` kills a Pugio run against a local API with SIGKILL. The killed run holds its lock for up to a minute, so the recorder waits for it, and that wait is the only time cut from any recording. `libra` removes one filter from a model on TPC-H data at scale 0.1. `tablemate` scans Guardmeerkat's sample app and keeps only the titles of the findings. `web.py` records the [arche web page](https://meerkatia.github.io/arche/web/) in Chromium at normal speed.

## Replay or regenerate

From the website checkout on Linux with Python 3.12, Bash, jq, Git and DejaVu Sans Mono, install pexpect, Pillow, and pyte. To replay without installing any agent software:

```sh
python3 _demo/terminal/render.py
```

To capture fresh sessions, use a disposable checkout with claude, codex, fons, arsenal, libra, arche and guardmeerkat on PATH, and the duckdb Python package. Run the following from an empty working folder outside the repository. The recorder uses a temporary home and downloads public plugins. Both scripts overwrite their corresponding files in assets/terminal. Name recordings after the script to redo only those. Inspect new recordings for paths and private information before publishing.

```sh
python3 /path/to/meerkatia.github.io/_demo/terminal/record.py
python3 /path/to/meerkatia.github.io/_demo/terminal/render.py
```
