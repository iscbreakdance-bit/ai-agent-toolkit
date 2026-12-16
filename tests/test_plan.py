import unittest
from agent_toolkit.plan import order_tasks

class PlanTests(unittest.TestCase):
    def test_order(self):
        self.assertEqual(order_tasks({"tasks": [
            {"id": "export", "depends_on": ["review"]},
            {"id": "plan"}, {"id": "review", "depends_on": ["plan"]}
        ]}), ["plan", "review", "export"])

    def test_cycle(self):
        with self.assertRaisesRegex(ValueError, "cycle"):
            order_tasks({"tasks": [{"id": "a", "depends_on": ["b"]},
                                   {"id": "b", "depends_on": ["a"]}]})

    def test_unknown_dependency(self):
        with self.assertRaisesRegex(ValueError, "Unknown"):
            order_tasks({"tasks": [{"id": "a", "depends_on": ["missing"]}]})

    def test_duplicate(self):
        with self.assertRaises(ValueError):
            order_tasks({"tasks": [{"id": "a"}, {"id": "a"}]})

    def test_invalid_dependencies(self):
        with self.assertRaises(ValueError):
            order_tasks({"tasks": [{"id": "a", "depends_on": "b"}]})

    def test_empty(self):
        self.assertEqual(order_tasks({"tasks": []}), [])
