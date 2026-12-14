# Terminal recordings

[Watch on the site](https://meerkatia.github.io/#terminal) · [한국어](https://meerkatia.github.io/ko/#terminal)

Bash ran in a real pseudo-terminal. A script typed the commands, recorded terminal output with timestamps and checked return codes. The GIFs replay that output with added color, a title bar, 100 ms timing resolution and a 3.6 s hold at the end. Longer sessions show extra scrollback. Use the matching [.cast files](../../assets/terminal) for original output and timing. PNGs show the final frames.

Claude Code 2.1.346 and Codex CLI 0.172.0-alpha.2 installed arche from Meerkatia/skills in temporary profiles. No agent prompts or inference calls are shown. The local runs use the Codex plugin scripts for arche and guardmeerkat, fons 0.6.0 and arsenal 1.5.1. The recorder sets ARCHE and GUARD to the installed script directories. It initializes the csv-cleanup example before recording fons, unregisters the raw CSV before the pipeline recording, and uses fons to query the resulting Parquet files. The dashboard is synthetic. The scanner's exit code 1 is expected.

## Replay or regenerate

From the website checkout on Linux with Python 3.12, Bash, jq, Git and DejaVu Sans Mono, install pexpect, Pillow, and pyte. To replay without installing any agent software:

```sh
python3 _demo/terminal/render.py
```

To capture fresh sessions, use a disposable checkout with claude, codex, fons and arsenal on PATH. Run the following from an empty working folder outside the repository. The recorder uses a temporary home and downloads public plugins. Both scripts overwrite their corresponding files in assets/terminal. Inspect new recordings for paths and private information before publishing.

```sh
python3 /path/to/meerkatia.github.io/_demo/terminal/record.py
python3 /path/to/meerkatia.github.io/_demo/terminal/render.py
```
