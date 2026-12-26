import math,pathlib,sys,unittest
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/"research"))
import naibbe_stateful_deck as d
class StatefulDeckTests(unittest.TestCase):
 def test_initial_probability(self):
  p=d.probabilities(d.INITIAL); self.assertAlmostEqual(p["alpha"],28/78); self.assertAlmostEqual(sum(p.values()),1)
 def test_depletion(self):
  s,_=d.draw(d.INITIAL,"alpha"); p=d.probabilities(s); self.assertAlmostEqual(p["alpha"],27/77); self.assertAlmostEqual(p["beta1"],14/77)
 def test_empty_resets(self):
  s={k:0 for k in d.INITIAL}; self.assertAlmostEqual(d.probabilities(s)["alpha"],28/78)
 def test_pair_sequential(self):
  s,lp=d.draw_pair(d.INITIAL,"alpha","alpha"); self.assertEqual(s["alpha"],26); self.assertAlmostEqual(lp,math.log(28/78)+math.log(27/77))
 def test_pair_crosses_reset(self):
  seq=[k for k,n in d.INITIAL.items() for _ in range(n)]
  s=d.INITIAL.copy()
  for k in seq: s,_=d.draw(s,k)
  self.assertEqual(sum(s.values()),0)
  s,lp=d.draw_pair(s,"alpha","alpha"); self.assertEqual(s["alpha"],26)
  self.assertAlmostEqual(lp,math.log(28/78)+math.log(27/77))
 def test_unavailable_card_rejected(self):
  s=d.INITIAL.copy()
  for _ in range(28): s,_=d.draw(s,"alpha")
  with self.assertRaises(ValueError): d.draw(s,"alpha")
if __name__=="__main__": unittest.main()
