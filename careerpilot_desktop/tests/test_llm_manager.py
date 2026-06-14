import unittest

from utils.llm_manager import LLMManager


class LLMManagerTest(unittest.TestCase):
    def test_default_api_key_is_not_a_placeholder(self):
        manager = LLMManager()

        self.assertFalse(
            manager.api_key and "YOUR_HUGGINGFACE_API_KEY_HERE" in manager.api_key,
            "Default API key should not be a fake placeholder.",
        )


if __name__ == "__main__":
    unittest.main()
