"""Context-driven routing must not stop at a standalone enhancement command."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from runtime.capabilities import discover_capabilities
from runtime.orchestrator import build_execution_plan

ROOT=Path(__file__).resolve().parents[1]

class ConversationIntegrationTests(unittest.TestCase):
    def test_plan_inherits_constraints_without_cross_project_leak(self):
        history=[
            {'role':'user','project_id':'a','content':'Use Flask. Frontend vanilla JS Bootstrap. No React.'},
            {'role':'user','project_id':'b','content':'Use Django and Tailwind.'},
        ]
        plan=build_execution_plan('Improve my dashboard GUI',ROOT,discover_capabilities(ROOT),history=history,project_id='a',interaction=True)
        locked=' '.join(plan['task_interpretation']['constraints'])
        self.assertIn('Flask',locked)
        self.assertNotIn('Django',locked)
        self.assertIn('conversation_context',plan)
        self.assertTrue(plan['clarification']['questions'])
        self.assertEqual(plan['task'],'Improve my dashboard GUI')

    def test_context_preserved_in_compile_cli(self):
        with tempfile.TemporaryDirectory() as tmp:
            hf=Path(tmp)/'h.json';hf.write_text(json.dumps([{'role':'user','project_id':'a','content':'Use Flask. No React.'}]))
            proc=subprocess.run([sys.executable,str(ROOT/'scripts/skick_runtime.py'),'compile','--project',str(ROOT),'--task','Make GUI modern','--history-file',str(hf),'--project-id','a','--interaction'],text=True,capture_output=True,timeout=20)
            self.assertEqual(proc.returncode,0,proc.stderr)
            data=json.loads(proc.stdout)
            self.assertIn('Flask',' '.join(data['task_interpretation']['constraints']))
            self.assertEqual(data['conversation_context']['project_id'],'a')
            self.assertTrue(data['clarification']['questions'])

    def test_default_compile_remains_backward_compatible(self):
        plan=build_execution_plan('Rename variable foo to bar.',ROOT,discover_capabilities(ROOT))
        self.assertNotIn('conversation_context',plan)
        self.assertNotIn('clarification',plan)

if __name__=='__main__':unittest.main()
