# Using loqug

Need hsts audit for HTTP exchanges without pulling in a framework? loqug does that one job in plain Python.


```sh
python -m loqug input.http
```

Or from code:

```python
from main import run

status = run(["--report", "data.http"])
print(status)
```

Exit status is 0 when every request passes, 1 when something needs attention, 2 on bad input.

## Options

| Flag | What it does |
|---|---|
| `--stdin` | read from standard input instead of a file |
| `--fix` | write a corrected copy next to the input |
| `--strict` | fail on the first problem instead of collecting all of them |
| `--max N` | stop after N requests |
| `--quiet` | print nothing, only set the exit code |
