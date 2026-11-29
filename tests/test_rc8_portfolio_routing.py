"""Reproductions derived from the reported RC7 3D portfolio self-test.

These are representative fixtures: the original verbatim benchmark input/logs were
not supplied. A separate real-model evaluation remains mandatory for host proof.
"""
import unittest
from pathlib import Path
from runtime.capabilities import discover_capabilities
from runtime.conversation import compile_conversation, plan_clarification
from runtime.depth import classify_task
from runtime.orchestrator import build_execution_plan
from runtime.prompt_intelligence import interpret_task

ROOT = Path(__file__).resolve().parents[1]


class PortfolioRoutingRegressionTests(unittest.TestCase):
    def test_hinglish_explicit_3d_portfolio_build_intent(self):
        task = 'Mere liye ek cinematic 3D portfolio website banao jisme interactive animation, motion graphics, responsive GUI ho.'
        decision = classify_task(task)
        spec = interpret_task(task, mode='strict_spec')
        self.assertTrue(decision.activate)
        self.assertEqual(decision.mode, 'build')
        self.assertIn('software_engineering', spec.domains)
        self.assertTrue(any('3D' in x or 'interactive' in x.lower() for x in spec.success_criteria))
        self.assertTrue(any('browser' in x.lower() for x in spec.verification_needs))
        self.assertNotEqual(spec.interpreted_goal, task.rstrip('.'))

    def test_design_request_activates_but_does_not_automatically_build(self):
        task = 'Mujhe ek 3D cinematic portfolio website chahiye, smooth scroll animations aur responsive design.'
        decision = classify_task(task)
        self.assertTrue(decision.activate)
        self.assertEqual(decision.mode, 'design')
        context = compile_conversation(task, history=[], project_id='my-portfolio')
        questions = plan_clarification(context)['questions']
        self.assertEqual([q['key'] for q in questions], ['portfolio_scope'])

    def test_portfolio_clarification_answer_is_not_reasked(self):
        history = [{'role': 'user', 'project_id': 'p', 'content': 'About, projects and contact; placeholders allowed', 'reply_to_question': 'portfolio_scope'}]
        context = compile_conversation('3D portfolio website ka design aur modern banao', history=history, project_id='p')
        self.assertNotIn('portfolio_scope', [q['key'] for q in plan_clarification(context)['questions']])

    def test_self_test_meta_intent_outranks_embedded_portfolio_request(self):
        task = '@SKick is prompt ki intelligence, routing aur clarification test karo: "Mera cinematic 3D portfolio website banao." Portfolio implement mat karo.'
        decision = classify_task(task)
        interpretation = interpret_task(task, mode='strict_spec')
        self.assertTrue(decision.activate)
        self.assertEqual(decision.mode, 'review')
        self.assertIn('SKick', interpretation.interpreted_goal)
        self.assertIn('evaluat', interpretation.interpreted_goal.lower())
        self.assertTrue(any('not implement' in x.lower() or 'do not implement' in x.lower() for x in interpretation.non_goals))
        plan = build_execution_plan(task, ROOT, discover_capabilities(ROOT), history=[], project_id='eval', interaction=True)
        self.assertEqual(plan['decision']['mode'], 'review')
        self.assertEqual(plan['execution_gate'], 'READY_FOR_EXECUTION')

    def test_quoted_evaluation_fixture_does_not_become_stack_policy(self):
        task = '@SKick self-test the prompt: "Use React and Tailwind for a 3D portfolio website." Only evaluate routing; do not build it.'
        history = compile_conversation(task, history=[], project_id='skick-eval')
        spec = interpret_task(task, mode='strict_spec', context=history)
        self.assertNotIn('Use React', spec.constraints)
        self.assertNotIn('Use Tailwind', spec.constraints)
        self.assertEqual(classify_task(task).mode, 'review')

    def test_build_and_test_portfolio_is_not_a_skick_self_test(self):
        task = 'Use SKick to build an interactive 3D portfolio website and test its animations.'
        self.assertEqual(classify_task(task).mode, 'build')
        self.assertNotIn('Evaluate SKick', interpret_task(task).interpreted_goal)

    def test_simple_3d_portfolio_in_english_build_mode(self):
        task = 'Build an interactive 3D portfolio website with cinematic transitions and responsive design.'
        decision = classify_task(task)
        self.assertTrue(decision.activate)
        self.assertEqual(decision.mode, 'build')

    def test_topic_only_portfolio_mentions_do_not_activate(self):
        for task in (
            'I saw a beautiful 3D portfolio website design yesterday.',
            'My 3D portfolio website has design inspiration from Awwwards.',
        ):
            with self.subTest(task=task):
                self.assertFalse(classify_task(task).activate)

    def test_review_and_debug_take_priority_over_portfolio_design(self):
        self.assertEqual(classify_task('Please review my 3D portfolio website.').mode, 'review')
        self.assertEqual(classify_task('Debug an intermittent crash in my 3D portfolio website.').mode, 'debug')

    def test_regular_portfolio_site_does_not_invent_3d_requirements(self):
        task = 'Build a simple portfolio website with no animation.'
        spec = interpret_task(task, mode='strict_spec')
        self.assertNotIn('3D', spec.interpreted_goal)
        self.assertNotIn('3D', ' '.join(spec.success_criteria))
        self.assertNotIn('3D', ' '.join(spec.verification_needs))

    def test_no_false_positive_on_financial_portfolio(self):
        task = 'Compare the portfolio allocation risk and returns of two ETF baskets.'
        decision = classify_task(task)
        self.assertNotEqual(decision.mode, 'design')
        self.assertNotEqual(decision.mode, 'build')

    def test_no_auto_activation_for_simple_creative_portfolio_phrase(self):
        self.assertFalse(classify_task('What does portfolio mean in design?').activate)
        self.assertFalse(classify_task('Translate the sentence "build a 3D portfolio website" into Hindi').activate)

    def test_explicit_stack_and_negative_framework_constraints_preserved(self):
        task = '3D portfolio website banao, vanilla HTML CSS JS Bootstrap use karo, React mat use karo.'
        spec = interpret_task(task, mode='strict_spec')
        joined = ' '.join(spec.constraints)
        self.assertIn('Bootstrap', joined)
        self.assertIn('React', joined)
        self.assertIn('vanilla', joined)


if __name__ == '__main__':
    unittest.main()
