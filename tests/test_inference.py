import unittest

from inference import detect_cause, detect_emotion, predict


class InferenceTests(unittest.TestCase):
    def test_detect_emotion_for_sad_sentence(self):
        self.assertEqual(detect_emotion('I am sad because I lost my ticket.'), 'sad')

    def test_detect_cause_for_because_clause(self):
        self.assertEqual(detect_cause('I am sad because I lost my ticket.'), 'I lost my ticket')

    def test_predict_returns_expected_structure(self):
        result = predict('I am happy because I passed the exam.')
        self.assertIn('emotion', result)
        self.assertIn('cause', result)
        self.assertIn('confidence', result)
        self.assertIn('intensity', result)
        self.assertIn('summary', result)
        self.assertIn('keywords', result)


if __name__ == '__main__':
    unittest.main()
