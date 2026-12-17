import unittest

from consistency_eval.checker import check_step_consistency


class TestConsistencyChecker(unittest.TestCase):
    def test_detects_direct_contradiction(self):
        res = check_step_consistency(["Endpoint A is idempotent", "Endpoint A is not idempotent"])
        self.assertFalse(res["consistent"])
        self.assertEqual(len(res["contradictions"]), 1)

        ok = check_step_consistency(["Endpoint A is idempotent", "Endpoint B is cached"])
        self.assertTrue(ok["consistent"])


if __name__ == "__main__":
    unittest.main()
