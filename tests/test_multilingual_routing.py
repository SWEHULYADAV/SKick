"""Multilingual fallback routing smoke and explicit constraint preservation."""
import unittest
from runtime.depth import classify_task
from runtime.prompt_intelligence import interpret_task
from runtime.intent_signals import semantic_hint_text

class MultilingualRoutingTests(unittest.TestCase):
    def test_hinglish_release_priority(self):
        decision=classify_task("SKick ko update karo aur security bhi review karo")
        self.assertEqual(decision.mode,"maintain")
        self.assertTrue(decision.activate)
        self.assertNotEqual(decision.depth,"quick")

    def test_devanagari_security(self):
        decision=classify_task("इस रिपॉजिटरी की सुरक्षा जांच करो")
        self.assertEqual(decision.mode,"security")
        self.assertTrue(decision.activate)

    def test_deep_hinglish_research(self):
        decision=classify_task("Isko detail me research karo")
        self.assertTrue(decision.activate)
        self.assertIn(decision.depth,{"standard","deep","exhaustive"})

    def test_constraints_keep_user_exact_words(self):
        prompt="Sirf is file ko change karo, baaki touch mat karna"
        result=interpret_task(prompt)
        self.assertEqual(result.original_request,prompt)
        self.assertTrue(any("sirf" in item.lower() for item in result.constraints))
        self.assertTrue(any("mat" in item.lower() for item in result.constraints))

    def test_short_creative_not_auto_activated(self):
        self.assertFalse(classify_task("Hindi mein 2 line ki kavita likho").activate)

    def test_owner_greenfield_python_web_build_in_hinglish(self):
        for task in (
            "Python ka naya web tool banana hai Bootstrap aur MCP ke saath",
            "Python mein naya dashboard banao HTML CSS JS Bootstrap ke saath",
        ):
            with self.subTest(task=task):
                decision = classify_task(task)
                self.assertTrue(decision.activate)
                self.assertEqual(decision.mode, "build")

    def test_signal_extraction_never_rewrites_user_input(self):
        source="Mere repo ka bug theek karo"
        value=semantic_hint_text(source)
        self.assertTrue(value.startswith(source))
        self.assertEqual(classify_task("2 + 2").depth, "quick")

if __name__=="__main__":
    unittest.main()
