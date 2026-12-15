# loqug

Need hsts audit for HTTP exchanges without pulling in a framework? loqug does that one job in plain Python.

loqug: compact http utility for hsts audit (python)

## Docs

- [Usage guide](./USAGE.md)
- [Design notes](./DESIGN.md)

## Install

```sh
pip install git+https://github.com/fehoz/loqug
```

No runtime dependencies. Tested with Python 3.10+.

## Usage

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

## Why

The tool exists because a 304 response carries no body, so validators matter. A related trap is that Access-Control-Allow-Origin cannot be '*' when credentials are included.

## Edge cases it handles

- Vary: Origin is needed when the allowed origin depends on the request.
- Redirects drop or keep the method depending on the status code.
- A CORS preflight is only sent for non-simple methods or headers.
- Header names are case-insensitive but some proxies still mangle them.

## FAQ

**What about very large inputs?**
It streams requests where the format allows, so memory stays roughly flat.

**Is the output stable?**
Yes. Findings are sorted, so two runs over the same input produce identical output.

**Does it change my HTTP exchanges?**
Only with `--fix`, and then it writes a new file; the input is never modified in place.

**Why not use a bigger library?**
Use one if you already depend on it. This is for scripts and CI jobs where a single file is easier to audit.


## Contributing

Small pull requests with a test case are welcome.

## Background

A 304 response carries no body, so validators matter. Access-Control-Allow-Origin cannot be '*' when credentials are included. Vary: Origin is needed when the allowed origin depends on the request. Redirects drop or keep the method depending on the status code. A CORS preflight is only sent for non-simple methods or headers. Header names are case-insensitive but some proxies still mangle them.

## Example report

```
loqug: request 1: warn - a 304 response carries no body, so validators matter
loqug: request 2: warn - Access-Control-Allow-Origin cannot be '*' when credentials a
loqug: request 3: warn - Vary: Origin is needed when the allowed origin depends on th
loqug: request 4: warn - redirects drop or keep the method depending on the status co
loqug: request 5: fix - a CORS preflight is only sent for non-simple methods or head
```

## Testing

The test suite feeds each edge case above through the main.py entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

Defaults are strict; flags relax them. Errors go to stderr and findings to stdout. Findings are sorted so output is stable.

## Changelog

- unreleased: initial version.
