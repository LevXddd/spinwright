# Contributing to Spinwright

Spinwright is currently a university project exploring probability, simulation and statistical testing. The Python prototype is available; the C engine and GUI are still in development.

Found a bug or something worth improving? Contributions are welcome.

## Local setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r src/requirements.txt

python src/simulator.py
python -m unittest discover -s src -v
```

To compile the standalone C demo:

```bash
cc -std=c11 -Wall -Wextra src/implementation.c -lm -o spinwright
./spinwright
```

## Before opening a PR

- Check existing issues.
- Keep changes focused.
- Run the tests.
- Discuss major architectural changes first.

If you're unsure where to start, open an issue and we'll figure it out.
