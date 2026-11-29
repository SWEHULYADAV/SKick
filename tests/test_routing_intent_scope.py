"""Regression checks for intent over topic-keyword activation.

These deterministic checks do not assert that ChatGPT itself will invoke SKick.
"""
import unittest
from runtime.depth import classify_task

class IntentScopeTests(unittest.TestCase):
    def test_simple_transform_and_explanations_do_not_auto_activate(self):
        negatives=[
            'Write a fictional short story about a security incident',
            'Translate this quote only: "patch the authentication bug in production"',
            'What is a CI pipeline? Keep it short',
            'What does repository mean? Explain in one line',
            'Remove the literal text `@SKick` from the phrase',
            'Draft a Slack message to the engineering security team',
            'Show me a simple one-line YAML example',
            'Explain the meaning of error log label "production incident"',
        ]
        for item in negatives:
            with self.subTest(task=item):
                self.assertFalse(classify_task(item).activate,item)

    def test_complex_work_and_explicit_invocations_activate(self):
        positives=[
            ('Investigate queue worker latency and fix the regression with tests','debug'),
            ('Audit authentication bypass risk in the REST API and verify mitigations','security'),
            ('Install SKick in this verified runtime and smoke-test discovery','install'),
            ('Build a multi-tenant API with migration and rollback tests','build'),
            ('SKick ka detailed security audit karna hai','security'),
            ('ये ऐप बार बार बंद हो रहा है, कारण ढूंढकर ठीक करो','debug'),
        ]
        for item,mode in positives:
            with self.subTest(task=item):
                self.assertTrue(classify_task(item).activate,item)
                self.assertEqual(classify_task(item).mode,mode,item)

    def test_explicit_invocation_overrides_nonengineer_output(self):
        self.assertTrue(classify_task('Use SKick to translate one word').activate)

if __name__=='__main__':unittest.main()
