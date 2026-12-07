# Antlife Capital Management Research

Phase 00 is active. Start with [the approved protocol](PROTOCOL.md) and [progress register](PROGRESS.md). The first investigation, ACM-000-001, asks what Antlife can investigate with the data, technology and resources available. All research uses simulated capital.

## Reproduce the Phase 00 environment

From the repository root, use Python 3.12. The dependency pins were verified on Linux x86-64 with Python 3.12.16.

```sh
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements-jupyter.txt
python -m pip check
python scripts/check_notebook.py
```

The check validates the notebook format and runs its cells in an in-process IPython kernel using synthetic data. On a workstation that permits local sockets, use `jupyter lab` for interactive work or run the separate-kernel check:

```sh
jupyter nbconvert --to notebook --execute --output-dir /tmp notebooks/environment_check.ipynb
```

Keep notebooks runnable in cell order from a fresh kernel, version their input references and clear outputs before committing. Run reusable Python tests with `python -m unittest discover -s tests` once simulator tests are added. Keep raw provider files and credentials out of Git. Use short task branches and focused commits for research changes. Identify each experiment and input snapshot in the corresponding registers.

[Original ACM-001 programme](research/Antlife_ACM-001_Capital_Management_Research_Programme.pdf)
