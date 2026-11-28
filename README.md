# ProblemForge — Verified Competitive Programming Problem Generator (v0.1)

An **initial working prototype**, built from standard-library Python. It is not yet a neural question generator, and it does not claim to invent genuinely novel contest problems.

## Available now

- Seed-controlled reproducible examples for the **shortest GCD-one subarray** problem family.
- Markdown problem statement, input/output constraints, and a computed sample answer.
- An optimized suffix-GCD solver and an independent brute-force oracle.
- Differential randomized testing, validation, and a command-line interface.

## Install and run

Python 3.10+ required.

```bash
python -m pip install -e .
python -m problemforge generate --seed 42 --n 8
python -m problemforge verify --trials 1000
printf '2\n15 14\n' | python -m problemforge solve
python -m unittest discover -s tests -v
```

## Research roadmap

1. Extend the generator to formal families in graphs, dynamic programming, number theory, and greedy algorithms.
2. Generate adversarial tests and verify against independent oracles.
3. Obtain difficulty judgments on generated problems from real solvers.
4. Train a differentiable **surrogate difficulty estimator**. Use gradient descent only on that estimator, and discrete search for problem structures.
5. Benchmark template-only, validator-guided, and surrogate-guided generation against one another.

## Limitations

- Generates parameterized variants of an existing mathematical family; **not guaranteed original**.
- No calibrated Codeforces difficulty or novelty score.
- No gradient descent or LLM integration at v0.1.
- Differential testing is empirical, not a formal proof of algorithm correctness.
- The solver operates on the included GCD family only.

The purpose of this repository is to establish a minimal reproducible baseline before evaluating optimization-guided generation.
