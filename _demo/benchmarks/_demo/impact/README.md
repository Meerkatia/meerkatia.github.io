# SQL Impact Lab

Run from this directory with Python 3.9+, Git and a checkout of [arche](https://github.com/Meerkatia/arche/tree/72b7764d5f22bd83ea97c074d5e51d41560a2a6).

```sh
python3 run.py /path/to/arche/skills/arche/scripts
```

The script compares each edit with the same baseline using both arche snapshots. It writes the column impact and SQLite sample results to assets/impact-data.js. Only the five bundled views and three fixed edits run during generation. The browser displays those results without executing SQL or uploading data. The first row is ordered by descending amount in orders and by the first column in the other views. The sample uses distinct customers and regions. Grouping key changes can also change aggregates in other datasets.
