# Working on the skill

```bash
python3 -m unittest discover -s tests -v   # regression tests for the sound profiler
python3 tools/build_zip.py                 # rebuild brand-naming.zip after any change
python3 tools/build_zip.py --check         # confirm the zip matches the folder
python3 tools/build_art.py                 # redraw the README pictures in docs/img/
```

A GitHub Action runs the tests and the zip check on every push.

The test cases are in `brand-naming/evals/`. The first results, and how they were run, are in
[docs/evals.md](docs/evals.md).
