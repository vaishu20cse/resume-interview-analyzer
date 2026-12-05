import json, subprocess, unittest
class AnalyzerTest(unittest.TestCase):
 def run_analysis(self,resume,job):
  p=subprocess.run(['python3','server/analyzer.py'],input=json.dumps({'resume':resume,'job':job}),text=True,capture_output=True,check=True)
  return json.loads(p.stdout)
 def test_match_and_missing(self):
  r=self.run_analysis('React and Python', 'React Python Docker')
  self.assertEqual(r['score'],67);self.assertEqual(r['missing'],['docker'])
 def test_no_supported_skills(self):
  r=self.run_analysis('Experience','Looking for a brilliant person')
  self.assertEqual(r['detected'],0);self.assertEqual(r['score'],0)
if __name__=='__main__': unittest.main()
