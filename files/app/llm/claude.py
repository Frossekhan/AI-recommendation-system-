"""Claude LLM adapter placeholder."""


class ClaudeClient:
    def extract_requirements(self, prompt: str) -> dict:
        raise NotImplementedError("Connect the Anthropic SDK here for production.")

    def explain_candidate(self, requirements: dict, candidate: dict) -> str:
        raise NotImplementedError("Connect the Anthropic SDK here for production.")

