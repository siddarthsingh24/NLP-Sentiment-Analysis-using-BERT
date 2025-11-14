from SentimentAnalysis.sentiment_analysis import sentiment_analyzer
import unittest
import json

class TestSentimentAnalyzer(unittest.TestCase):
    def test_positive_sentiment(self):
        # Test case for positive sentiment
        response = sentiment_analyzer('I love working with Python')
        result = json.loads(response)
        self.assertEqual(result['result']['type'], 'positive')
        self.assertGreater(result['result']['polarity'], 0)
    
    def test_negative_sentiment(self):
        # Test case for negative sentiment
        response = sentiment_analyzer('I hate working with Python')
        result = json.loads(response)
        self.assertEqual(result['result']['type'], 'negative')
        self.assertLess(result['result']['polarity'], 0)
    
    def test_neutral_sentiment(self):
        # Test case for neutral sentiment
        response = sentiment_analyzer('Python is a programming language')
        result = json.loads(response)
        self.assertEqual(result['result']['type'], 'neutral')

if __name__ == '__main__':
    unittest.main()