import unittest,json
from pathlib import Path
from rank_fusion_counterexample import run
class Tests(unittest.TestCase):
 def test_parameter_change_can_reverse_first_result(self):
  d=json.loads(Path('examples/demo.json').read_text());d['depths']=[3];r=run(d)['experiments'];self.assertEqual(r[0]['ranking'][0]['id'],'a');self.assertEqual(r[1]['ranking'][0]['id'],'b')
 def test_contributions_sum_to_reported_score(self):
  r=run(json.loads(Path('examples/demo.json').read_text()))
  for e in r['experiments']:
   for doc in e['ranking']:self.assertAlmostEqual(doc['score'],sum(p['contribution']for p in doc['contributions']))
 def test_prefix_cutoff_does_not_infer_missing_rank(self):
  r=run({'rankings':[{'id':'r','items':['a','b']}],'constants':[0],'depths':[1]})['experiments'][0];self.assertEqual([x['id']for x in r['ranking']],['a'])
 def test_duplicate_item_rejected(self):
  with self.assertRaises(ValueError):run({'rankings':[{'id':'r','items':['a','a']}]})
