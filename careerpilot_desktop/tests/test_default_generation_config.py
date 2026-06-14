import unittest

from utils.llm_manager import LLMManager


class DefaultGenerationConfigTest(unittest.TestCase):
    def test_default_manager_uses_huggingface_and_does_not_require_placeholder_key(self):
        manager = LLMManager()

        self.assertEqual(manager.api_provider, "huggingface")
        self.assertTrue(manager.is_configured())


if __name__ == "__main__":
    unittest.main()
