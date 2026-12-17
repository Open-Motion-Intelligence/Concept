import json
from pathlib import Path
import shutil
import tempfile
import unittest
from demo import HERE, create_bundle, verify_bundle, compute, fit_clock

class DemoTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.root=Path(self.tmp.name)
        self.inputs=self.root/'inputs'
        shutil.copytree(HERE/'fixtures',self.inputs)
    def tearDown(self): self.tmp.cleanup()
    def test_alignment_and_transfer(self):
        out=self.root/'export'; manifest=create_bundle(self.inputs,out)
        self.assertEqual(len(json.loads((out/'result.json').read_text())['matches']),3)
        self.assertAlmostEqual(manifest['clock_mapping']['scale'],10/9.99)
        self.assertLess(manifest['clock_mapping']['max_anchor_residual_s'],1e-8)
        dest=self.root/'destination'; shutil.copytree(out,dest)
        self.assertEqual(verify_bundle(dest),manifest)
    def test_tamper(self):
        out=self.root/'export'; create_bundle(self.inputs,out)
        (out/'originals/imu.csv').write_text('tampered')
        with self.assertRaisesRegex(ValueError,'Digest mismatch'): verify_bundle(out)
    def test_insufficient_anchors(self):
        with self.assertRaises(ValueError): fit_clock([(0,.2)])
    def test_ambiguous_match(self):
        with (self.inputs/'imu.csv').open('a') as f: f.write('d,1.81,10.0\n')
        with self.assertRaisesRegex(ValueError,'ambiguous'): compute(self.inputs)
    def test_extrapolation(self):
        with (self.inputs/'imu.csv').open('a') as f: f.write('d,11.0,10.0\n')
        with self.assertRaisesRegex(ValueError,'Extrapolation'): compute(self.inputs)
    def test_bad_units_header(self):
        path=self.inputs/'shots.csv'; path.write_text(path.read_text().replace('ball_speed_m_s','ball_speed_mph'))
        with self.assertRaisesRegex(ValueError,'Unexpected header'): compute(self.inputs)
    def test_missing_match(self):
        path=self.inputs/'imu.csv'; path.write_text(path.read_text().replace('b,4.797,14.0\n',''))
        with self.assertRaisesRegex(ValueError,'Missing'): compute(self.inputs)

if __name__=='__main__': unittest.main()
