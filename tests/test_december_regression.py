import unittest
from rank_fusion_counterexample import run

class DecemberRegression(unittest.TestCase):
    def test_large_grid_is_rejected_before_materializing_contributions(self):
        rankings = [{"id":str(i),"items":[str(j) for j in range(1000)]} for i in range(4)]
        with self.assertRaisesRegex(ValueError,"contribution budget"):
            run({"rankings":rankings,"constants":list(range(60)),"depths":[1000]})
        report = run({"rankings":rankings,"constants":[0],"depths":[10]})
        self.assertEqual(len(report["experiments"][0]["ranking"]),10)
