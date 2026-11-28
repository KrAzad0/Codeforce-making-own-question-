"""Standard-library-only, reproducible prototype problem generator."""
from __future__ import annotations
from dataclasses import dataclass
from math import gcd
import random

@dataclass(frozen=True)
class Problem:
    family: str
    title: str
    statement: str
    constraints: str
    sample_input: str
    sample_output: str
    explanation: str
    seed: int

    def markdown(self) -> str:
        return (f"# {self.title}\n\n{self.statement}\n\n"
                f"## Constraints\n{self.constraints}\n\n"
                f"## Sample input\n```text\n{self.sample_input}```\n\n"
                f"## Sample output\n```text\n{self.sample_output}```\n\n"
                f"## Explanation\n{self.explanation}\n")

def gcd_fast(a: list[int]) -> int:
    """Shortest nonempty gcd-one window, or -1. Distinct suffix GCD states."""
    states: dict[int, int] = {}
    best = len(a) + 1
    for x in a:
        nxt = {x: 1}
        for g, length in states.items():
            ng = gcd(g, x)
            nxt[ng] = min(nxt.get(ng, len(a) + 1), length + 1)
        states = nxt
        if 1 in states:
            best = min(best, states[1])
    return best if best <= len(a) else -1

def gcd_bruteforce(a: list[int]) -> int:
    best = len(a) + 1
    for i in range(len(a)):
        g = 0
        for j in range(i, len(a)):
            g = gcd(g, a[j])
            if g == 1:
                best = min(best, j - i + 1)
                break
    return best if best <= len(a) else -1

def solve(text: str) -> str:
    vals = [int(v) for v in text.split()]
    if not vals:
        raise ValueError("missing n")
    n = vals[0]
    if not 1 <= n <= 200_000 or len(vals) != n + 1:
        raise ValueError("expected n in [1, 200000] followed by n numbers")
    a = vals[1:]
    if any(not 1 <= x <= 1_000_000_000 for x in a):
        raise ValueError("array elements must be in [1, 1e9]")
    return f"{gcd_fast(a)}\n"

def generate(seed: int = 0, n: int = 8) -> Problem:
    if not 1 <= n <= 200_000:
        raise ValueError("n must be in [1, 200000]")
    rng = random.Random(seed)
    a = [rng.randint(2, 100) for _ in range(n)]
    example = f"{n}\n" + " ".join(map(str, a)) + "\n"
    return Problem(
        family="minimum-subarray-gcd-one",
        title="Shortest Coprime Window",
        statement=("Given an array of n positive integers, find the length of the "
                   "shortest nonempty contiguous subarray whose greatest common "
                   "divisor is exactly 1. Print -1 if no such subarray exists. "
                   "Input: first line n; second line n integers. Output: one integer."),
        constraints="1 <= n <= 200000; 1 <= a[i] <= 10^9.",
        sample_input=example,
        sample_output=solve(example),
        explanation="Compute each candidate window GCD; the reference solver tracks distinct suffix GCDs.",
        seed=seed,
    )

def verify(trials: int = 1000, seed: int = 0) -> None:
    if trials < 0:
        raise ValueError("trials must be nonnegative")
    rng = random.Random(seed)
    fixtures = [[1], [2], [2, 4, 8], [6, 10, 15], [15, 14], [1, 1]]
    for a in fixtures:
        assert gcd_fast(a) == gcd_bruteforce(a), a
    for _ in range(trials):
        a = [rng.randint(1, 100) for _ in range(rng.randint(1, 16))]
        fast, slow = gcd_fast(a), gcd_bruteforce(a)
        if fast != slow:
            raise AssertionError(f"Mismatch {a}: fast={fast}, slow={slow}")
