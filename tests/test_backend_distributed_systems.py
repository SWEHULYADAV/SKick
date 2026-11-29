import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class BackendDistributedSystemsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc_path = ROOT / "core/backend-distributed-systems.md"
        cls.content = cls.doc_path.read_text(encoding="utf-8")

    def test_document_exists_and_is_substantial(self):
        self.assertTrue(self.doc_path.is_file())
        self.assertGreater(len(self.content.splitlines()), 60)

    def test_adaptive_routing_filter_present(self):
        self.assertIn("Project-Adaptive Routing Filter", self.content)
        self.assertIn("Profile A: CLI", self.content)
        self.assertIn("Profile B: Standard Web API", self.content)
        self.assertIn("Profile C: Event", self.content)
        self.assertIn("Profile D: Distributed", self.content)

    def test_priority_1_reliability_coverage(self):
        self.assertIn("Priority 1: Reliability", self.content)
        for term in [
            "Rate Limiting", "Timeouts", "Retries", "Exponential Backoff",
            "Circuit Breakers", "Idempotency", "Dead Letter Queue",
            "Indexing", "Connection Pooling", "Backups", "Monitoring & Alerting"
        ]:
            self.assertIn(term, self.content)

    def test_priority_2_scalability_coverage(self):
        self.assertIn("Priority 2: Scalability", self.content)
        for term in [
            "Multi-Tier Caching", "Cache Invalidation", "Load Balancing",
            "Horizontal Scaling", "CDN", "Message Queues", "Pub/Sub",
            "Read Replicas", "Sharding", "Backpressure"
        ]:
            self.assertIn(term, self.content)

    def test_priority_3_security_coverage(self):
        self.assertIn("Priority 3: Security", self.content)
        for term in [
            "IAM", "Secrets Management", "OAuth", "JWT Rotation", "TLS",
            "WAF", "DDoS", "XSS", "SSRF", "CSRF", "CORS"
        ]:
            self.assertIn(term, self.content)

    def test_priority_4_delivery_coverage(self):
        self.assertIn("Priority 4: Delivery", self.content)
        for term in [
            "CI/CD", "Docker", "Kubernetes", "Helm", "Liveness & Readiness",
            "Blue-Green & Canary", "Terraform", "Postmortems"
        ]:
            self.assertIn(term, self.content)

    def test_priority_5_advanced_architecture_coverage(self):
        self.assertIn("Priority 5: Advanced Distributed Architecture", self.content)
        for term in [
            "Saga Pattern", "CAP", "PACELC", "Optimistic vs Pessimistic Locks",
            "Leader Election", "Multi-Region", "Chaos Engineering",
            "Tail Latency", "gRPC", "WebSockets", "SSE"
        ]:
            self.assertIn(term, self.content)

    def test_skill_references_distributed_systems_module(self):
        skill_text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("core/backend-distributed-systems.md", skill_text)


if __name__ == "__main__":
    unittest.main()
