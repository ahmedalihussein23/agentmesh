import unittest
from agentmesh.core import Task,execute,validate
class MeshTests(unittest.TestCase):
 def test_dependency_order_and_outputs(self):
  tasks=[Task('b','double',('a',)),Task('a','seed')]
  r=execute(tasks,{'seed':lambda _:2,'double':lambda x:x['a']*2});self.assertEqual(r['outputs']['b'],4)
 def test_cycle_rejected(self):
  with self.assertRaisesRegex(ValueError,'cycle'):validate([Task('a','x',('b',)),Task('b','x',('a',))])
 def test_approval_denial_skips_dependents(self):
  r=execute([Task('a','x',requires_approval=True),Task('b','x',('a',))],{'x':lambda _:1},approve=lambda _:False);self.assertEqual(r['states']['b'],'skipped_dependency')
