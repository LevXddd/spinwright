# Contributing to Spinwright

Spinwright is a university project about statistical testing of simulated outcomes. Contributions to the Python prototype, tests and documentation are welcome. The C engine and graphical interface shown in Design v5 are still planned or under development; the current C file is a small standalone demonstration.

## Getting started

Fork the repository, clone your fork and run the following from its root (Linux/macOS):

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r src/requirements.txt
python src/simulator.py
python -m unittest discover -s src -v
```

The Python demonstration runs repeated experiments against the reference distribution and prints the number flagged by the test. The existing standalone C example can be built separately:

```sh
cc -std=c11 -Wall -Wextra -pedantic src/implementation.c -lm -o /tmp/spinwright-demo
/tmp/spinwright-demo
```

## What to work on

- Check the [open issues](https://github.com/LevXddd/spinwright/issues) before starting. Leave a short comment if you want to take one.
- For a bug, include the input, expected behaviour, actual behaviour and steps to reproduce it.
- Discuss larger changes to the simulation engine, statistical methods or design before opening a pull request.

## Pull requests

Keep changes focused. Include a test for a bug fix or new behaviour and run the existing tests before submitting. Explain what changed, why, and which commands you actually ran. If you could not run a check, say so.

When reporting experimental results, record the seed, weights, sample size and software versions. Distinguish selected demonstration data from independent experiments. A statistically significant result is not proof of intentional bias; failure to reject a model is not proof of fairness. Do not add claims based only on mockups or unexecuted experiments.

See [simulation principles](docs/simulation.md) and the [planned experiment protocol](docs/protocol.md) for background. Contributions are made under the repository's [MIT license](LICENSE).
