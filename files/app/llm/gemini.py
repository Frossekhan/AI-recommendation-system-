"""Gemini LLM adapter placeholder."""


class GeminiClient:
    def extract_requirements(self, prompt: str) -> dict:
        raise NotImplementedError("Connect the Gemini SDK here for production.")

    def explain_candidate(self, requirements: dict, candidate: dict) -> str:
        raise NotImplementedError("Connect the Gemini SDK here for production.")

