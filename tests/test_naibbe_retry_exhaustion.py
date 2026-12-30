import importlib.util,unittest
from pathlib import Path
R=Path(__file__).resolve().parents[1]
S=importlib.util.spec_from_file_location("retry_exhaustion",R/"research/naibbe_retry_exhaustion.py")
M=importlib.util.module_from_spec(S);S.loader.exec_module(M)
class T(unittest.TestCase):
 def test_integer_dp_counts_are_nonnegative(self):
  n=M.cycle_count({("alpha","alpha"),("beta1","beta2")},39);self.assertGreaterEqual(n,0)
 def test_ue_cannot_reject_all_attempts_in_one_deck(self):
  m,a,h,n=M.load(R/"research/vendor/naibbe-tables-5145f526.csv")
  self.assertEqual((len(a),n),(23,414));self.assertEqual(h,"4e7cfd54b7ec66515d39a51e11ec97e8e19b643b0b189124eebc3982e707dcec")
  r=M.calc(m,a,"ue");self.assertEqual((r["full_78_card_decks"],r["final_partial_deck_attempts"]),(256,16))
  self.assertEqual(r["p39_exact_numerator"],0);self.assertTrue(r["impossible_to_reject_all_39_attempts_in_one_deck"])
  self.assertEqual(r["p_all_10000_rejected"],0.0)
if __name__=="__main__":unittest.main()
