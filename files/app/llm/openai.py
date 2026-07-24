"""OpenAI LLM adapter placeholder."""


class OpenAIClient:
    def extract_requirements(self, prompt: str) -> dict:
        raise NotImplementedError("Connect the OpenAI SDK here for production.")

    def explain_candidate(self, requirements: dict, candidate: dict) -> str:
        raise NotImplementedError("Connect the OpenAI SDK here for production.")

