import unittest
from src.assistant.core import JarvisAssistant

class TestJarvisAssistant(unittest.TestCase):

    def setUp(self):
        self.assistant = JarvisAssistant()

    def test_retrieve_weather(self):
        weather = self.assistant.retrieve_weather("London")
        self.assertIn("temperature", weather)
        self.assertIn("description", weather)

    def test_send_email(self):
        result = self.assistant.send_email("test@example.com", "Test Subject", "Test Body")
        self.assertTrue(result)

    def test_search_wikipedia(self):
        summary = self.assistant.search_wikipedia("Python (programming language)")
        self.assertIn("Python", summary)

    def test_analyze_sentiment(self):
        sentiment = self.assistant.analyze_sentiment("I love programming!")
        self.assertEqual(sentiment, "positive")

if __name__ == '__main__':
    unittest.main()