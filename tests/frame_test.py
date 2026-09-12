import importlib.util,unittest
from pathlib import Path
s=importlib.util.spec_from_file_location('frame_source',Path(__file__).parents[1]/'tools/frame_source.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class TestFrame(unittest.TestCase):
 def test_length(self):self.assertEqual(len(m.frame(32,16,0)),32*16*3)
 def test_change(self):self.assertNotEqual(m.frame(32,16,0),m.frame(32,16,1))
 def test_bad_dimensions(self):
  with self.assertRaises(ValueError):m.frame(0,10,0)
if __name__=='__main__':unittest.main()
