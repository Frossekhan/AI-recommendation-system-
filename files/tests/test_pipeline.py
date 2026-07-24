import unittest

from app.services.recommendation_service import recommend_from_prompt


class PipelineTest(unittest.TestCase):
    def test_genai_prompt_recommends_john_first(self):
        prompt = (
            "Recommend the best candidates for our GenAI Developer role. "
            "We need Python, FastAPI, LangChain, RAG, Docker, and good communication. "
            "Experience should be at least 2 years."
        )
        requirements, top, _all_results = recommend_from_prompt(prompt, top_n=3)

        self.assertEqual(requirements["role"], "GenAI Developer")
        self.assertGreaterEqual(len(top), 1)
        self.assertEqual(top[0]["candidate"]["name"], "John")
        self.assertEqual(top[0]["fit"], "Strong Fit")


if __name__ == "__main__":
    unittest.main()

