import unittest

from runtime.depth import classify_task
from runtime.prompt_intelligence import interpret_task


class TestSlashCommands(unittest.TestCase):
    def test_slash_commands_activate_skick(self):
        commands = [
            "/skick",
            "/spec Auth refresh token service",
            "/plan Build dark mode landing page",
            "/breakdown Stripe subscription webhooks",
            "/execute",
            "/verify",
            "/review HEAD~1",
            "/research eBPF XDP zero-copy packet drop",
            "/enhance Fix the auth token refresh",
            "/simplify src/services/order.ts",
            "/bughunt concurrent session logins",
            "/doctor",
        ]
        for cmd in commands:
            with self.subTest(command=cmd):
                decision = classify_task(cmd)
                self.assertTrue(decision.activate, f"Slash command {cmd} failed to activate SKick")

    def test_slash_commands_mode_routing(self):
        expected_modes = {
            "/spec Auth service": "design",
            "/enhance Write a landing page": "design",
            "/plan Build landing page": "build",
            "/breakdown Complex feature": "build",
            "/execute": "build",
            "/simplify src/order.ts": "build",
            "/verify": "review",
            "/review HEAD~1": "review",
            "/doctor": "review",
            "/research Raft consensus protocol": "research",
            "/bughunt concurrent map access": "debug",
        }
        for cmd, expected_mode in expected_modes.items():
            with self.subTest(command=cmd):
                decision = classify_task(cmd)
                self.assertEqual(decision.mode, expected_mode, f"Command {cmd} expected mode {expected_mode}, got {decision.mode}")

    def test_slash_commands_prompt_goal_interpretation(self):
        plan_task = interpret_task("/plan Build dark mode landing page")
        self.assertIn("plan", plan_task.interpreted_goal.lower())
        self.assertIn("landing page", plan_task.interpreted_goal.lower())

        spec_task = interpret_task("/spec Auth refresh token service")
        self.assertIn("specification", spec_task.interpreted_goal.lower())
        self.assertIn("auth refresh token", spec_task.interpreted_goal.lower())

        verify_task = interpret_task("/verify")
        self.assertIn("verification suite", verify_task.interpreted_goal.lower())


if __name__ == "__main__":
    unittest.main()
