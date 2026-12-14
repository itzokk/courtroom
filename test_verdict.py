import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import court


class VerdictTests(unittest.TestCase):
    def test_tally(self):
        for votes, expected in [
            (["GUILTY", "NOT GUILTY", None], ("HUNG JURY", 1, 1, 1)),
            (["GUILTY", "GUILTY", "NOT GUILTY"], ("GUILTY", 2, 1, 0)),
            (["NOT GUILTY", "NOT GUILTY", "unknown"], ("NOT GUILTY", 0, 2, 1)),
            ([None, "unknown", None], ("HUNG JURY", 0, 0, 3)),
        ]:
            with self.subTest(votes=votes), tempfile.TemporaryDirectory() as work:
                jobs = []
                for i, vote in enumerate(votes):
                    output = Path(work) / str(i)
                    if vote:
                        output.write_text(f"**VOTE**: {vote}\nREASON: evidence")
                    jobs.append({"output": str(output)})
                state = {"dir": work, "jury": [{"name": str(i)} for i in range(3)]}
                with patch.object(court, "jobs", return_value=jobs):
                    result = court.tally(state)
                self.assertEqual(tuple(result[k] for k in
                    ("verdict", "guilty", "not_guilty", "no_vote")), expected)


if __name__ == "__main__":
    unittest.main()
