import unittest

from chatbot import get_response


class ChatbotResponseTests(unittest.TestCase):
    def test_greeting_is_case_and_space_insensitive(self):
        self.assertIn("Hello", get_response("  HELLO  ")["text"])

    def test_exit_command_ends_chat(self):
        self.assertTrue(get_response("bye")["end"])

    def test_empty_message_is_handled(self):
        self.assertIn("didn't catch", get_response("   ")["text"])

    def test_unknown_message_has_fallback(self):
        self.assertIn("still learning", get_response("quantum banana")["text"])

    def test_weather_disclaimer_is_honest(self):
        self.assertIn("real-time weather", get_response("weather today")["text"])


if __name__ == "__main__":
    unittest.main()
