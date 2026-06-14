"""
LLM Manager - Flexible API Support
Supports ANY LLM API (HuggingFace, OpenAI, Claude, Groq, Ollama, etc.)
No default - user provides their own API key
"""

import requests
import json
from typing import Optional


class LLMManager:
    """
    Flexible LLM Manager - Supports any API
    User provides API key in Settings
    No defaults - completely flexible
    """

    def __init__(self):
        """Initialize LLM Manager with a usable default provider."""
        self.api_provider = "huggingface"
        self.api_key: Optional[str] = None
        self.api_endpoint: Optional[str] = None
        self.model: Optional[str] = None

    def set_api(self, provider: str, api_key: str, endpoint: Optional[str] = None, model: Optional[str] = None):
        """
        Set API configuration
        
        Args:
            provider: Type of API ('huggingface', 'openai', 'claude', 'groq', 'ollama', 'custom')
            api_key: API key from provider
            endpoint: Custom endpoint URL (optional)
            model: Model name (optional)
        """
        self.api_provider = provider
        self.api_key = api_key
        self.api_endpoint = endpoint
        self.model = model

    def get_effective_provider(self) -> str:
        """Return the selected provider, with a safe default for blank state only."""
        provider = (self.api_provider or "").strip().lower()
        if not provider:
            return "huggingface"
        return provider

    def is_configured(self) -> bool:
        """Check whether the active provider can be used for generation."""
        provider = self.get_effective_provider()
        if not provider:
            return False

        # API key is the most direct signal, but custom endpoints and local
        # providers may be usable without a key if the endpoint itself is set.
        if self.api_key:
            return True

        free_providers = {"huggingface", "ollama"}
        if provider in free_providers:
            return True

        if provider == "custom":
            return bool(self.api_endpoint or self.model)

        return False

    def generate_response(self, prompt: str, max_tokens: int = 1024) -> str:
        """
        Generate response using configured API
        
        Args:
            prompt: Input prompt
            max_tokens: Maximum tokens in response
            
        Returns:
            Generated text response
        """
        # Check if API is configured
        if not self.is_configured():
            return "❌ ERROR: No API configured!\n\nPlease:\n1. Go to Settings tab\n2. Select your API provider\n3. Enter your API key\n4. Click Save Settings\n\nThen try again."

        try:
            provider = self.get_effective_provider()
            self.api_provider = provider

            if provider == "huggingface":
                return self._generate_huggingface(prompt, max_tokens)
            elif provider in ("openai", "azure_openai"):
                return self._generate_openai(prompt, max_tokens)
            elif provider == "together":
                return self._generate_together(prompt, max_tokens)
            elif provider == "claude":
                return self._generate_claude(prompt, max_tokens)
            elif provider == "groq":
                return self._generate_groq(prompt, max_tokens)
            elif provider in ("google", "gemini"):
                return self._generate_google(prompt, max_tokens)
            elif provider == "copilot":
                return self._generate_copilot(prompt, max_tokens)
            elif provider == "deepseek":
                return self._generate_deepseek(prompt, max_tokens)
            elif provider == "mistral":
                return self._generate_mistral(prompt, max_tokens)
            elif provider == "ollama":
                return self._generate_ollama(prompt, max_tokens)
            elif provider == "custom":
                return self._generate_custom(prompt, max_tokens)
            else:
                return f"❌ Unknown API provider: {provider}"
        except Exception as e:
            return f"❌ API Error: {str(e)}\n\nTroubleshooting:\n1. Check your API key is correct\n2. Check internet connection\n3. Check API provider is online\n4. Try a different API provider"

    def _generate_huggingface(self, prompt: str, max_tokens: int) -> str:
        """Generate using HuggingFace Inference API."""
        headers = {"Content-Type": "application/json"}
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"

        # Use custom endpoint or default
        endpoint = self.api_endpoint or "https://api-inference.huggingface.co/models/mistralai/Mistral-7B-Instruct-v0.1"

        payload = {
            "inputs": prompt,
            "parameters": {
                "max_new_tokens": min(max_tokens, 2048),
                "temperature": 0.7,
                "top_p": 0.95,
            }
        }

        try:
            response = requests.post(
                endpoint,
                headers=headers,
                json=payload,
                timeout=60
            )

            if response.status_code == 200:
                result = response.json()
                if isinstance(result, list) and len(result) > 0:
                    return result[0].get("generated_text", "No response generated")
                return str(result)
            elif response.status_code == 401:
                return "❌ Invalid HuggingFace API key\n\nGet one from: https://huggingface.co/settings/tokens"
            else:
                return f"❌ HuggingFace API Error {response.status_code}: {response.text}"

        except requests.exceptions.Timeout:
            return "❌ HuggingFace request timed out.\n\nTry again or switch to a local provider such as Ollama."
        except requests.exceptions.ConnectionError as e:
            return "❌ Unable to reach HuggingFace right now.\n\nCheck your internet connection or switch to Ollama (Local) in Settings."
        except Exception as e:
            return f"❌ HuggingFace Error: {str(e)}\n\nCheck your internet connection or switch to a different provider in Settings."

    def _generate_together(self, prompt: str, max_tokens: int) -> str:
        """Generate using Together AI (OpenAI-compatible endpoint)."""
        if not self.api_key:
            return "❌ Together AI API key required"

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }

        payload = {
            "model": self.model or "meta-llama/Llama-3.1-70B-Instruct-Turbo",
            "messages": [
                {"role": "system", "content": "You are a helpful career advisor."},
                {"role": "user", "content": prompt},
            ],
            "max_tokens": max_tokens,
            "temperature": 0.7,
        }

        try:
            endpoint = self.api_endpoint or "https://api.together.xyz/v1/chat/completions"
            response = requests.post(
                endpoint,
                headers=headers,
                json=payload,
                timeout=60,
            )

            if response.status_code == 200:
                result = response.json()
                return result["choices"][0]["message"]["content"]
            elif response.status_code == 401:
                return "❌ Invalid Together AI API key\n\nGet one from: https://api.together.xyz/settings/api-keys"
            else:
                return f"❌ Together AI Error {response.status_code}: {response.text}"

        except Exception as e:
            return f"❌ Together AI Error: {str(e)}"

    def _generate_google(self, prompt: str, max_tokens: int) -> str:
        """Generate using Google Gemini-compatible endpoint."""
        if not self.api_key:
            return "❌ Google Gemini API key required"

        endpoint = self.api_endpoint or "https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent"
        headers = {"Content-Type": "application/json"}
        params = {"key": self.api_key}
        payload = {
            "contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {"maxOutputTokens": min(max_tokens, 2048), "temperature": 0.7},
        }

        try:
            response = requests.post(endpoint, headers=headers, params=params, json=payload, timeout=60)
            if response.status_code == 200:
                result = response.json()
                candidates = result.get("candidates", [])
                if candidates:
                    parts = candidates[0].get("content", {}).get("parts", [])
                    if parts:
                        return "".join(part.get("text", "") for part in parts if isinstance(part, dict))
                return str(result)
            if response.status_code in (401, 403):
                return "❌ Invalid Google Gemini API key"
            return f"❌ Google Gemini Error {response.status_code}: {response.text}"
        except Exception as e:
            return f"❌ Google Gemini Error: {str(e)}"

    def _generate_copilot(self, prompt: str, max_tokens: int) -> str:
        """Generate using GitHub Copilot-compatible endpoint if configured by the user."""
        if not self.api_key:
            return "❌ GitHub Copilot token required"

        endpoint = self.api_endpoint or "https://api.githubcopilot.com/chat/completions"
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
            "Accept": "application/json",
        }
        payload = {
            "model": self.model or "gpt-4o-mini",
            "messages": [
                {"role": "system", "content": "You are a helpful career advisor."},
                {"role": "user", "content": prompt},
            ],
            "max_tokens": max_tokens,
            "temperature": 0.7,
        }

        try:
            response = requests.post(endpoint, headers=headers, json=payload, timeout=60)
            if response.status_code == 200:
                result = response.json()
                return result["choices"][0]["message"]["content"]
            if response.status_code in (401, 403):
                return "❌ Invalid GitHub Copilot token or permissions"
            return f"❌ GitHub Copilot Error {response.status_code}: {response.text}"
        except Exception as e:
            return f"❌ GitHub Copilot Error: {str(e)}"

    def _generate_deepseek(self, prompt: str, max_tokens: int) -> str:
        """Generate using DeepSeek-compatible endpoint."""
        if not self.api_key:
            return "❌ DeepSeek API key required"

        endpoint = self.api_endpoint or "https://api.deepseek.com/v1/chat/completions"
        headers = {"Authorization": f"Bearer {self.api_key}", "Content-Type": "application/json"}
        payload = {
            "model": self.model or "deepseek-chat",
            "messages": [{"role": "user", "content": prompt}],
            "max_tokens": max_tokens,
        }

        try:
            response = requests.post(endpoint, headers=headers, json=payload, timeout=60)
            if response.status_code == 200:
                result = response.json()
                return result["choices"][0]["message"]["content"]
            if response.status_code in (401, 403):
                return "❌ Invalid DeepSeek API key"
            return f"❌ DeepSeek Error {response.status_code}: {response.text}"
        except Exception as e:
            return f"❌ DeepSeek Error: {str(e)}"

    def _generate_mistral(self, prompt: str, max_tokens: int) -> str:
        """Generate using Mistral-compatible endpoint."""
        if not self.api_key:
            return "❌ Mistral API key required"

        endpoint = self.api_endpoint or "https://api.mistral.ai/v1/chat/completions"
        headers = {"Authorization": f"Bearer {self.api_key}", "Content-Type": "application/json"}
        payload = {
            "model": self.model or "mistral-small-latest",
            "messages": [{"role": "user", "content": prompt}],
            "max_tokens": max_tokens,
        }

        try:
            response = requests.post(endpoint, headers=headers, json=payload, timeout=60)
            if response.status_code == 200:
                result = response.json()
                return result["choices"][0]["message"]["content"]
            if response.status_code in (401, 403):
                return "❌ Invalid Mistral API key"
            return f"❌ Mistral Error {response.status_code}: {response.text}"
        except Exception as e:
            return f"❌ Mistral Error: {str(e)}"

    def _generate_openai(self, prompt: str, max_tokens: int) -> str:
        """Generate using OpenAI API"""
        if not self.api_key:
            return "❌ OpenAI API key required"

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }

        payload = {
            "model": self.model or "gpt-3.5-turbo",
            "messages": [
                {"role": "system", "content": "You are a helpful career advisor."},
                {"role": "user", "content": prompt}
            ],
            "max_tokens": max_tokens,
            "temperature": 0.7,
        }

        try:
            endpoint = self.api_endpoint or "https://api.openai.com/v1/chat/completions"
            response = requests.post(
                endpoint,
                headers=headers,
                json=payload,
                timeout=60
            )

            if response.status_code == 200:
                result = response.json()
                return result["choices"][0]["message"]["content"]
            elif response.status_code == 401:
                return "❌ Invalid OpenAI API key\n\nGet one from: https://platform.openai.com/api-keys"
            else:
                return f"❌ OpenAI Error {response.status_code}: {response.text}"

        except Exception as e:
            return f"❌ OpenAI Error: {str(e)}"

    def _generate_claude(self, prompt: str, max_tokens: int) -> str:
        """Generate using Anthropic Claude API"""
        if not self.api_key:
            return "❌ Claude API key required"

        headers = {
            "x-api-key": self.api_key,
            "Content-Type": "application/json",
            "anthropic-version": "2023-06-01",
        }

        payload = {
            "model": self.model or "claude-3-sonnet-20240229",
            "max_tokens": min(max_tokens, 4096),
            "messages": [
                {"role": "user", "content": prompt}
            ],
        }

        try:
            endpoint = self.api_endpoint or "https://api.anthropic.com/v1/messages"
            response = requests.post(
                endpoint,
                headers=headers,
                json=payload,
                timeout=60
            )

            if response.status_code == 200:
                result = response.json()
                return result["content"][0]["text"]
            elif response.status_code == 401:
                return "❌ Invalid Claude API key\n\nGet one from: https://console.anthropic.com/"
            else:
                return f"❌ Claude Error {response.status_code}: {response.text}"

        except Exception as e:
            return f"❌ Claude Error: {str(e)}"

    def _generate_groq(self, prompt: str, max_tokens: int) -> str:
        """Generate using Groq API"""
        if not self.api_key:
            return "❌ Groq API key required"

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }

        payload = {
            "model": self.model or "mixtral-8x7b-32768",
            "messages": [
                {"role": "system", "content": "You are a helpful career advisor."},
                {"role": "user", "content": prompt}
            ],
            "max_tokens": max_tokens,
            "temperature": 0.7,
        }

        try:
            endpoint = self.api_endpoint or "https://api.groq.com/openai/v1/chat/completions"
            response = requests.post(
                endpoint,
                headers=headers,
                json=payload,
                timeout=60
            )

            if response.status_code == 200:
                result = response.json()
                return result["choices"][0]["message"]["content"]
            elif response.status_code == 401:
                return "❌ Invalid Groq API key\n\nGet one from: https://console.groq.com/"
            else:
                return f"❌ Groq Error {response.status_code}: {response.text}"

        except Exception as e:
            return f"❌ Groq Error: {str(e)}"

    def _generate_ollama(self, prompt: str, max_tokens: int) -> str:
        """Generate using Ollama (Local)"""
        try:
            endpoint = self.api_endpoint or "http://localhost:11434"
            
            response = requests.post(
                f"{endpoint}/api/generate",
                json={
                    "model": self.model or "mistral",
                    "prompt": prompt,
                    "stream": False,
                },
                timeout=120
            )

            if response.status_code == 200:
                result = response.json()
                return result.get("response", "No response generated")
            else:
                return "❌ Ollama not responding\n\nMake sure Ollama is running:\n1. Download from ollama.ai\n2. Run: ollama serve\n3. In another terminal: ollama pull mistral"

        except Exception as e:
            return f"❌ Ollama Error: {str(e)}\n\nOllama not running locally. Install and run it first."

    def _generate_custom(self, prompt: str, max_tokens: int) -> str:
        """Generate using custom API endpoint, including OpenAI-compatible ones."""
        if not self.api_endpoint:
            return "❌ Custom API endpoint required\n\nProvide your custom API URL in endpoint field"

        try:
            endpoint = self.api_endpoint.strip()
            headers = {"Content-Type": "application/json"}
            if self.api_key:
                headers["Authorization"] = f"Bearer {self.api_key}"

            is_openai_compatible = any(token in endpoint.lower() for token in ("/chat/completions", "/v1/chat/completions", "openai"))

            if is_openai_compatible:
                payload = {
                    "model": self.model or "gpt-3.5-turbo",
                    "messages": [
                        {"role": "system", "content": "You are a helpful career advisor."},
                        {"role": "user", "content": prompt},
                    ],
                    "max_tokens": max_tokens,
                    "temperature": 0.7,
                }
            else:
                payload = {
                    "prompt": prompt,
                    "max_tokens": max_tokens,
                    "model": self.model,
                    "temperature": 0.7,
                }

            response = requests.post(endpoint, headers=headers, json=payload, timeout=60)

            if response.status_code == 200:
                result = response.json()
                if isinstance(result, dict):
                    if "choices" in result and result["choices"]:
                        message = result["choices"][0].get("message", {})
                        if isinstance(message, dict) and "content" in message:
                            return message["content"]
                    if "generated_text" in result:
                        return result["generated_text"]
                    if isinstance(result.get("text"), str):
                        return result["text"]
                    if isinstance(result.get("response"), str):
                        return result["response"]
                    if isinstance(result.get("content"), str):
                        return result["content"]
                return str(result)

            if response.status_code in (401, 403):
                return "❌ Invalid custom API key or permissions. Check your endpoint and credentials."

            return f"❌ Custom API Error {response.status_code}: {response.text}"

        except requests.exceptions.Timeout:
            return "❌ Custom API request timed out. Check the endpoint and try again."
        except requests.exceptions.ConnectionError as e:
            return f"❌ Unable to reach the custom API endpoint: {str(e)}"
        except Exception as e:
            return f"❌ Custom API Error: {str(e)}"

    def get_status(self) -> dict:
        """Get API status"""
        return {
            "configured": self.is_configured(),
            "provider": self.api_provider,
            "has_key": bool(self.api_key),
            "model": self.model,
        }

    def get_supported_apis(self) -> list:
        """Get list of supported APIs"""
        return [
            {
                "name": "HuggingFace",
                "id": "huggingface",
                "free": False,
                "url": "https://huggingface.co/settings/tokens",
                "description": "Get token from HuggingFace"
            },
            {
                "name": "OpenAI",
                "id": "openai",
                "free": False,
                "url": "https://platform.openai.com/api-keys",
                "description": "ChatGPT API (paid)"
            },
            {
                "name": "Claude (Anthropic)",
                "id": "claude",
                "free": False,
                "url": "https://console.anthropic.com/",
                "description": "Claude API (paid)"
            },
            {
                "name": "Groq",
                "id": "groq",
                "free": True,
                "url": "https://console.groq.com/",
                "description": "Free API (with limits)"
            },
            {
                "name": "Together AI",
                "id": "together",
                "free": True,
                "url": "https://api.together.xyz/settings/api-keys",
                "description": "OpenAI-compatible API with free credits"
            },
            {
                "name": "Ollama (Local)",
                "id": "ollama",
                "free": True,
                "url": "https://ollama.ai",
                "description": "Run AI locally (completely free, offline)"
            },
            {
                "name": "Custom API",
                "id": "custom",
                "free": False,
                "url": "",
                "description": "Your own API endpoint"
            },
        ]
