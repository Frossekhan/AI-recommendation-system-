import unittest

from app.llm.prompts import REQUIREMENT_EXTRACTION_PROMPT


class LlmPromptTest(unittest.TestCase):
    def test_requirement_prompt_has_placeholder(self):
        self.assertIn("{prompt}", REQUIREMENT_EXTRACTION_PROMPT)


if __name__ == "__main__":
    unittest.main()

