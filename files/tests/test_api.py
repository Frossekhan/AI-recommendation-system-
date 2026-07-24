import unittest

from app.api.recommendation import recommendations_from_prompt


class ApiTest(unittest.TestCase):
    def test_prompt_recommendation_route_shape(self):
        response = recommendations_from_prompt({
            "prompt": "Recommend GenAI Developer candidates with Python, RAG, Docker and 2 years experience."
        })

        self.assertIn("requirements", response)
        self.assertIn("recommendations", response)


if __name__ == "__main__":
    unittest.main()

