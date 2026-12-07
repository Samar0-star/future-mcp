import pytest
import asyncio
from unittest.mock import AsyncMock, patch, MagicMock
from future.config import Settings
from future.reasoning import llm_client

def test_get_nvidia_api_keys():
    test_settings = Settings(
        NVIDIA_API_KEY="key1",
        NVIDIA_API_KEYS="key2, key3; key1,  key4 "
    )
    keys = test_settings.get_nvidia_api_keys()
    assert keys == ["key2", "key3", "key1", "key4"]

def test_mask_key():
    assert llm_client._mask_key("") == "None"
    assert llm_client._mask_key("short") == "***"
    assert llm_client._mask_key("nvapi-1234567890abcdef") == "...abcdef"

def test_round_robin_and_zero_latency_failover():
    async def _run():
        with patch.object(Settings, "get_nvidia_api_keys", return_value=["keyA", "keyB"]):
            llm_client._key_counter = 0

            # Mock httpx responses: first attempt gives 429, second attempt gives 200
            mock_resp_429 = MagicMock()
            mock_resp_429.status_code = 429
            mock_resp_429.text = "Rate limit exceeded"

            mock_resp_200 = MagicMock()
            mock_resp_200.status_code = 200
            mock_resp_200.json.return_value = {
                "choices": [{"message": {"content": "Autonomous LLM reasoning output."}}]
            }

            calls = []
            async def mock_post(url, headers=None, json=None, timeout=None):
                auth = headers.get("Authorization")
                calls.append((json.get("model"), auth))
                if auth == "Bearer keyA":
                    return mock_resp_429
                return mock_resp_200

            with patch("httpx.AsyncClient") as mock_client_cls:
                mock_client = AsyncMock()
                mock_client.post.side_effect = mock_post
                mock_client_cls.return_value.__aenter__.return_value = mock_client

                result = await llm_client.ask_llm("sys", "user")
                assert result == "Autonomous LLM reasoning output."
                # First tried keyA (429), then immediately tried keyB (200)
                assert calls[0][1] == "Bearer keyA"
                assert calls[1][1] == "Bearer keyB"

    asyncio.run(_run())
