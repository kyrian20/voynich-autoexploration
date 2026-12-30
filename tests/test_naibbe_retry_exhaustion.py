import importlib.util,unittest
from pathlib import Path
R=Path(__file__).resolve().parents[1]
S=importlib.util.spec_from_file_location("retry_exhaustion",R/"research/naibbe_retry_exhaustion.py")
M=importlib.util.module_from_spec(S);S.loader.exec_module(M)
class T(unittest.TestCase):
 def test_cycle_probability_bounds(self):
  p=M.cycle({("alpha","alpha"),("beta1","beta2")},39);self.assertGreaterEqual(p,0);self.assertLessEqual(p,1)
 def test_ue_exact_exhaustion(self):
  m,a,h,n=M.load(R/"research/vendor/naibbe-tables-5145f526.csv")
  self.assertEqual((len(a),n),(23,414));self.assertEqual(h,"4e7cfd54b7ec66515d39a51e11ec97e8e19b643b0b189124eebc3982e707dcec")
  r=M.calc(m,a,"ue");self.assertEqual((r["full_78_card_decks"],r["final_partial_deck_attempts"]),(256,16))
if __name__=="__main__":unittest.main()
