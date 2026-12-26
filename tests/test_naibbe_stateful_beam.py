import pathlib,sys,unittest,math
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/"research"))
from naibbe_stateful_beam import infer

def flat(a,b): return 0.0

class BeamTests(unittest.TestCase):
 def test_prefers_deck_plausible_path(self):
  rows=[
   [{"deck_class":"alpha","plaintext":"a","log_emission":0.0},{"deck_class":"beta1","plaintext":"b","log_emission":0.0}],
   [{"deck_class":"alpha","plaintext":"a","log_emission":0.0},{"deck_class":"beta1","plaintext":"b","log_emission":0.0}],
  ]
  got=infer(rows,flat,beam_width=100)
  self.assertIsNotNone(got)
  self.assertEqual(len(got.text),2)
 def test_language_context_can_break_tie(self):
  rows=[[{"deck_class":"alpha","plaintext":"a"},{"deck_class":"beta1","plaintext":"b"}]]
  got=infer(rows,lambda p,c: 0.0 if (p,c)==("","b") else -10.0)
  self.assertEqual(got.text,"b")
 def test_empty_candidates_returns_none(self):
  self.assertIsNone(infer([[]],flat))
 def test_invalid_beam_rejected(self):
  with self.assertRaises(ValueError): infer([],flat,0)

if __name__=="__main__": unittest.main()
