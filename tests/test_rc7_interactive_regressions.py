"""Focused conversation interaction guards (RED/GREEN)."""
import unittest
from pathlib import Path
from runtime.conversation import compile_conversation, plan_clarification
from runtime.constraint_signals import extract_requirement_items
from runtime.capabilities import discover_capabilities
from runtime.orchestrator import build_execution_plan

ROOT=Path(__file__).resolve().parents[1]

class ClarificationGuardTests(unittest.TestCase):
    def test_unrelated_dono_does_not_silence_gui_question(self):
        context=compile_conversation('GUI modern banao',history=[
            {'role':'user','project_id':'x','content':'Is sprint mein dono API bugs fix karne hain.'}
        ],project_id='x')
        self.assertEqual([q['key'] for q in plan_clarification(context)['questions']],['design_scope'])

    def test_labeled_design_answer_silences_duplicate_question(self):
        context=compile_conversation('GUI modern banao',history=[
            {'role':'user','project_id':'x','content':'Dono','reply_to_question':'design_scope'}
        ],project_id='x')
        self.assertEqual(plan_clarification(context)['questions'],[])

    def test_technology_question_is_not_a_user_technology_decision(self):
        req=extract_requirement_items('Should I use React? Use Flask for backend.')
        self.assertNotIn('Use React',[x['requirement'] for x in req])
        self.assertIn('Use Flask for backend',[x['requirement'] for x in req])

    def test_compilation_gate_must_pause_when_clarification_needed(self):
        plan=build_execution_plan('Please redesign my GUI',ROOT,discover_capabilities(ROOT),history=[],project_id='x',interaction=True)
        self.assertEqual(plan['execution_gate'],'AWAITING_CLARIFICATION')

    def test_compilation_gate_is_ready_when_task_is_clear(self):
        plan=build_execution_plan('Rename variable foo to bar in file.py',ROOT,discover_capabilities(ROOT),history=[],project_id='x',interaction=True)
        self.assertEqual(plan['execution_gate'],'READY_FOR_EXECUTION')

if __name__=='__main__':unittest.main()
