import importlib.util, pathlib, unittest, math
P=pathlib.Path(__file__).resolve().parents[1]/"research"/"naibbe-blind-inverse-sallust-noise.py"
spec=importlib.util.spec_from_file_location("naibbe_pilot",P)
m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

class SpaceChannelTests(unittest.TestCase):
    def test_observed_true_boundary_includes_internal_nonboundary(self):
        self.assertAlmostEqual(m.space_channel_log(0,2,4,{2},.1,.1),2*math.log(.9))
    def test_deleted_true_boundary_includes_internal_nonboundary(self):
        self.assertAlmostEqual(m.space_channel_log(0,2,4,set(),.1,.1),math.log(.1)+math.log(.9))
    def test_inserted_internal_boundary(self):
        self.assertAlmostEqual(m.space_channel_log(0,3,4,{1},.1,.1),2*math.log(.1)+math.log(.9))
    def test_impossible_insert_under_zero_noise(self):
        self.assertIsNone(m.space_channel_log(0,2,4,{1},0.,0.))
    def test_zero_noise_accepts_true_boundary_and_rejects_false_one(self):
        self.assertEqual(m.space_channel_log(0,2,4,{2},0.,0.),0.)
        self.assertIsNone(m.space_channel_log(0,1,4,{2},0.,0.))

if __name__=="__main__": unittest.main()
