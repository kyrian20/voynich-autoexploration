import importlib.util, pathlib, unittest
ROOT=pathlib.Path(__file__).resolve().parents[1]
SRC=ROOT/'research/vendor/naibbe-v2-5145f526.py'
spec=importlib.util.spec_from_file_location('naibbe_v2_pinned',SRC)
mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
class TestPinnedNaibbe(unittest.TestCase):
 def test_78_card_weights(self):
  self.assertEqual(mod.CARD_WEIGHTS[True],{'alpha':28,'beta1':14,'beta2':11,'beta3':11,'gamma1':7,'gamma2':7})
  self.assertEqual(sum(mod.CARD_WEIGHTS[True].values()),78)
 def test_standard_channel_parameters(self):
  self.assertEqual(mod.RESPACING,17); self.assertEqual(mod.SPACE_REMOVAL_RATE,0.03); self.assertTrue(mod.UNAMBIGUOUS)
 def test_mapping_catalog_loaded(self):
  self.assertTrue(mod.bigram_catalog); self.assertTrue(mod.unigram_glyphs)
if __name__=='__main__': unittest.main(verbosity=2)
