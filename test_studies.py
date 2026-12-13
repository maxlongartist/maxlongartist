import unittest
from ledger import Block, replay, sample
from permissions import compare
from retrieval import evaluate


class Studies(unittest.TestCase):
    def test_overlap(self):
        self.assertEqual(evaluate(False, True), 1)
        self.assertAlmostEqual(evaluate(False, False), 9 / 11)

    def test_held_out(self):
        for ids in (True, False):
            self.assertAlmostEqual(evaluate(True, ids), .8)

    def test_promotion(self):
        a = dict(manifest_version=3, optional_permissions=["tabs"])
        b = dict(manifest_version=3, permissions=["tabs"])
        self.assertEqual(compare(a, b), ([("permissions", "tabs")],
                                         [("optional_permissions", "tabs")]))

    def test_injection_scope(self):
        a = dict(manifest_version=3)
        b = dict(a, content_scripts=[dict(matches=["<all_urls>"])] * 2)
        self.assertEqual(compare(a, b), ([("content_scripts.matches", "<all_urls>")], []))

    def test_branch_selection(self):
        self.assertEqual(replay(sample, "chosen"), (14, {"A": -10, "B": 6, "C": 3, "D": 1}))
        self.assertEqual(replay(sample, "stale")[0], 18)

    def test_bad_ancestry(self):
        for parent in ("missing", "loop"):
            with self.assertRaises(ValueError):
                replay({"loop": Block(parent, [])}, "loop")

    def test_conflicting_duplicate(self):
        with self.assertRaises(ValueError):
            replay({"r": Block(None, [("t", 0, "A", "B", n) for n in (1, 2)])}, "r")
