import json
import math
from pathlib import Path
import unittest
from unit import solve

class SyntheticUnitTests(unittest.TestCase):
    def test_independent_fixtures(self):
        suites = json.loads(Path(__file__).with_name("test-cases.json").read_text())
        for suite, cases in suites.items():
            for case in cases:
                with self.subTest(suite=suite, case=case["id"]):
                    expect = case["expect"]
                    if expect["kind"] == "value_error":
                        with self.assertRaises(ValueError):
                            solve(case["input"])
                    elif expect["kind"] == "equals":
                        self.assertEqual(json.dumps(solve(case["input"]), sort_keys=True, allow_nan=False),
                                         json.dumps(expect["value"], sort_keys=True, allow_nan=False))
                    elif expect["kind"] == "approx":
                        value = solve(case["input"])
                        self.assertIn(type(value), (int, float))
                        self.assertTrue(math.isclose(value, expect["value"], rel_tol=0, abs_tol=expect["abs_tol"]))
                    else:
                        self.fail("Unknown synthetic expectation")
if __name__ == "__main__":
    unittest.main()
