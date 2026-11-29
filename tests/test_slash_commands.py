import unittest

from runtime.depth import classify_task
from runtime.prompt_intelligence import interpret_task


class TestSlashCommands(unittest.TestCase):
    def test_slash_commands_activate_skick(self):
        commands = [
            "/skick",
            "/skick spec Auth refresh token service",
            "/skick:plan Build dark mode landing page",
            "/skick-plan Build dark mode landing page",
            "/skick breakdown Stripe subscription webhooks",
            "/skick execute",
            "/skick verify",
            "/skick review HEAD~1",
            "/skick research eBPF XDP zero-copy packet drop",
            "/skick enhance Fix the auth token refresh",
            "/skick simplify src/services/order.ts",
            "/skick bughunt concurrent session logins",
            "/skick:bughunt concurrent session logins",
            "/skick doctor",
        ]
        for cmd in commands:
            with self.subTest(command=cmd):
                decision = classify_task(cmd)
                self.assertTrue(decision.activate, f"Slash command {cmd} failed to activate SKick")

    def test_native_platform_commands_not_hijacked(self):
        # Native commands belonging to Antigravity, Claude Code, etc. must NOT be hijacked
        native_commands = [
            "/plan",
            "/review",
            "/doctor",
            "/goal",
            "/compact",
            "/schedule",
            "/browser",
            "/teamwork",
            "/boost",
        ]
        for cmd in native_commands:
            with self.subTest(command=cmd):
                decision = classify_task(cmd)
                self.assertFalse(
                    decision.activate,
                    f"Native command '{cmd}' was incorrectly hijacked by SKick!",
                )

    def test_slash_commands_mode_routing(self):
        expected_modes = {
            "/skick spec Auth service": "design",
            "/skick enhance Write a landing page": "design",
            "/skick:plan Build landing page": "build",
            "/skick plan Build landing page": "build",
            "/skick breakdown Complex feature": "build",
            "/skick execute": "build",
            "/skick simplify src/order.ts": "build",
            "/skick verify": "review",
            "/skick review HEAD~1": "review",
            "/skick doctor": "review",
            "/skick research Raft consensus protocol": "research",
            "/skick bughunt concurrent map access": "debug",
            "/skick:bughunt concurrent map access": "debug",
        }
        for cmd, expected_mode in expected_modes.items():
            with self.subTest(command=cmd):
                decision = classify_task(cmd)
                self.assertEqual(decision.mode, expected_mode, f"Command {cmd} expected mode {expected_mode}, got {decision.mode}")

    def test_slash_commands_prompt_goal_interpretation(self):
        plan_task = interpret_task("/skick plan Build dark mode landing page")
        self.assertIn("plan", plan_task.interpreted_goal.lower())
        self.assertIn("landing page", plan_task.interpreted_goal.lower())

        plan_colon = interpret_task("/skick:plan Build dark mode landing page")
        self.assertIn("plan", plan_colon.interpreted_goal.lower())
        self.assertIn("landing page", plan_colon.interpreted_goal.lower())

        spec_task = interpret_task("/skick spec Auth refresh token service")
        self.assertIn("specification", spec_task.interpreted_goal.lower())
        self.assertIn("auth refresh token", spec_task.interpreted_goal.lower())

        verify_task = interpret_task("/skick verify")
        self.assertIn("verification suite", verify_task.interpreted_goal.lower())


if __name__ == "__main__":
    unittest.main()
