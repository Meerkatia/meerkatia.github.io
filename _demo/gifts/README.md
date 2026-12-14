# Who gets credit for a gift?

Use Linux, Python 3.12, Git, fons 0.6.0 on PATH and de-libra 1.5.1 (tested from Meerkatia/de-arsenal at f50acf4). From a checkout of this website:

```sh
python3 -m venv /tmp/gift-env
. /tmp/gift-env/bin/activate
pip install de-libra==1.5.1
git clone https://github.com/Meerkatia/arche.git /tmp/gift-arche
git -C /tmp/gift-arche checkout ca577e94eff7bcec0eea18707fcd5de8d5bc37c0
python _demo/gifts/run.py /tmp/gift-arche/skills/arche/scripts > observed.json
diff -u _demo/gifts/results.json observed.json
```

The script builds temporary Git revisions from the sibling impact views. It writes the same synthetic orders to CSV for fons and SQLite for Libra. Integer primary keys follow insertion order. The account comparison uses the three views as CTEs. The order comparison is a separate diagnostic projection retaining order_id. The script asserts both sets of change counts and the number of source exceptions. No network services or model calls are used in the experiment.
