import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import unittest

import main


class SettingsLogicTest(unittest.TestCase):
    def test_provider_names_are_normalized_to_supported_ids(self):
        self.assertEqual(main.resolve_provider_id("HuggingFace"), "huggingface")
        self.assertEqual(main.resolve_provider_id("OpenAI"), "openai")
        self.assertEqual(main.resolve_provider_id("Claude (Anthropic)"), "claude")
        self.assertEqual(main.resolve_provider_id("Together AI"), "together")
        self.assertEqual(main.resolve_provider_id("Ollama (Local)"), "ollama")
        self.assertEqual(main.resolve_provider_id("Custom API"), "custom")

    def test_famous_provider_aliases_are_supported(self):
        self.assertEqual(main.resolve_provider_id("Google Gemini"), "google")
        self.assertEqual(main.resolve_provider_id("GitHub Copilot"), "copilot")
        self.assertEqual(main.resolve_provider_id("Azure OpenAI"), "azure_openai")
        self.assertEqual(main.resolve_provider_id("DeepSeek"), "deepseek")
        self.assertEqual(main.resolve_provider_id("Mistral AI"), "mistral")


if __name__ == "__main__":
    unittest.main()
