import unittest, sys, pathlib
sys.path.insert(0,str(pathlib.Path(__file__).parent.parent))
from core import run_research, Researcher
class T(unittest.TestCase):
 def test_report(self):
  d=run_research("computer vision face recognition")
  self.assertIn("Research Report",d["report"]); self.assertEqual(len(d["agents"]),4); self.assertTrue(d["findings"])
 def test_search_relevance(self):
  self.assertEqual(Researcher().search("face recognition embeddings")[0]["title"],"Computer Vision Basics")
 def test_empty_topic(self):
  with self.assertRaises(ValueError): run_research(" ")
if __name__=="__main__": unittest.main()
