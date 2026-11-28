import unittest
from problemforge.core import gcd_fast, generate, solve, verify

class TestGenerator(unittest.TestCase):
    def test_known(self):
        self.assertEqual(gcd_fast([6, 10, 15]), 3)
        self.assertEqual(gcd_fast([2, 4, 8]), -1)
        self.assertEqual(gcd_fast([1]), 1)
        self.assertEqual(solve("2\n15 14\n"), "2\n")

    def test_reproducible(self):
        self.assertEqual(generate(42), generate(42))
        self.assertNotEqual(generate(42).sample_input, generate(43).sample_input)

    def test_sample(self):
        p = generate(17)
        self.assertEqual(solve(p.sample_input), p.sample_output)

    def test_differential(self):
        verify(300, 42)

    def test_validation(self):
        with self.assertRaises(ValueError):
            solve("2\n1\n")
        with self.assertRaises(ValueError):
            generate(n=0)

if __name__ == "__main__":
    unittest.main()
