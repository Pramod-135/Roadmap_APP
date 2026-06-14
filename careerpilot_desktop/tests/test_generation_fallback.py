import unittest

from utils.llm_manager import LLMManager


class GenerationFallbackTest(unittest.TestCase):
    def test_blank_provider_uses_huggingface_default(self):
        manager = LLMManager()
        manager.set_api("", "")

        self.assertEqual(manager.get_effective_provider(), "huggingface")

    def test_explicit_api_provider_stays_on_that_provider(self):
        manager = LLMManager()
        manager.set_api("openai", "")

        self.assertEqual(manager.get_effective_provider(), "openai")

    def test_custom_provider_with_endpoint_is_configured_even_without_key(self):
        manager = LLMManager()
        manager.set_api("custom", "", endpoint="https://example.test/v1/chat/completions")

        self.assertTrue(manager.is_configured())


if __name__ == "__main__":
    unittest.main()
