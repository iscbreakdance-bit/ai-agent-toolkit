import unittest
from unittest.mock import patch
from agent_toolkit import local_ai

class LocalAITests(unittest.TestCase):
    @patch("agent_toolkit.local_ai.request_json")
    def test_generation(self, request):
        request.side_effect = [{"models": [{"name": "synthetic-model"}]},
                               {"done": True, "response": "Sample response"}]
        self.assertEqual(local_ai.generate("synthetic-model", "Hello"), "Sample response")
        self.assertEqual(request.call_args.args[2]["stream"], False)

    @patch("agent_toolkit.local_ai.request_json")
    def test_unknown_model(self, request):
        request.return_value = {"models": []}
        with self.assertRaises(ValueError):
            local_ai.generate("absent", "Hello")
        self.assertEqual(request.call_count, 1)

    @patch("agent_toolkit.local_ai.request_json")
    def test_comfy_status(self, request):
        request.side_effect = [{"devices": [{}]}, {"exec_info": {"queue_remaining": 2}}]
        self.assertEqual(local_ai.comfy_status(),
                         {"reachable": True, "device_count": 1, "queue_remaining": 2})

    @patch("agent_toolkit.local_ai.http.client.HTTPConnection")
    def test_no_redirect(self, connect):
        connection = connect.return_value
        connection.getresponse.return_value.status = 302
        with self.assertRaises(RuntimeError):
            local_ai.request_json(11434, "/api/tags")
        connect.assert_called_once_with("127.0.0.1", 11434, timeout=120)
        connection.close.assert_called_once()

    @patch("agent_toolkit.local_ai.http.client.HTTPConnection")
    def test_reject_endpoint(self, connect):
        with self.assertRaises(ValueError):
            local_ai.request_json(8188, "/interrupt")
        connect.assert_not_called()
