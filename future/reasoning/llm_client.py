"""LLM Client for the FUTURE OS.

Provides a unified interface that checks for an Anthropic API key.
If present, uses Claude 3.5 Sonnet for deep reasoning.
If missing, returns the compiled prompt so the local IDE LLM can fulfill it.
"""

import asyncio
import os
import json
import logging
import httpx
from typing import Optional

from future.config import settings

logger = logging.getLogger(__name__)

_key_counter = 0
_pool_lock: Optional[asyncio.Lock] = None

def _get_pool_lock() -> asyncio.Lock:
    global _pool_lock
    if _pool_lock is None:
        _pool_lock = asyncio.Lock()
    return _pool_lock

def _mask_key(key: str) -> str:
    """Masks an API key for safe logging (OWASP compliant)."""
    if not key:
        return "None"
    if len(key) <= 8:
        return "***"
    return f"...{key[-6:]}"

async def _get_next_key_index(pool_size: int) -> int:
    """Atomically rotates the key counter to distribute load evenly across keys."""
    global _key_counter
    lock = _get_pool_lock()
    async with lock:
        idx = _key_counter % pool_size
        _key_counter += 1
        return idx

async def ask_llm(system_prompt: str, user_prompt: str, max_tokens: int = 2048) -> str:
    """
    High-throughput reasoning client with:
    - Preemptive round-robin key distribution (aggregates 40 RPM x N keys)
    - Zero-latency instant failover on 429 / rate-limit
    - Graceful local delegation fallback
    """
    nvidia_keys = settings.get_nvidia_api_keys()

    if nvidia_keys:
        num_keys = len(nvidia_keys)
        start_idx = await _get_next_key_index(num_keys)

        primary_model = settings.NVIDIA_MODEL or "deepseek-ai/deepseek-v4.1-flash"
        models_to_try = [primary_model]
        for fallback in [
            "deepseek-ai/deepseek-v4.1-flash",
            "nvidia/nemotron-3.5-lightning-30b-a3b",
            "nvidia/nemotron-3-ultra-550b-a55b",
            "nvidia/nemotron-3.5-super-vl-120b-a12b",
            "z-ai/glm-5.3-flash",
            "stepfun-ai/step-5-preview",
        ]:
            if fallback not in models_to_try:
                models_to_try.append(fallback)

        for model_name in models_to_try:
            payload = {
                "model": model_name,
                "messages": [
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                "max_tokens": max_tokens
            }

            # Optimized per-model timeout: 10s for DeepSeek in case of upstream queueing, 35s for fast generative models
            timeout_seconds = 10.0 if (model_name == primary_model and "deepseek" in model_name) else 35.0

            # Zero-latency failover across the key pool for this model
            for attempt in range(num_keys):
                key_idx = (start_idx + attempt) % num_keys
                active_key = nvidia_keys[key_idx]
                masked = _mask_key(active_key)

                headers = {
                    "Authorization": f"Bearer {active_key}",
                    "Content-Type": "application/json",
                    "Accept": "application/json"
                }

                try:
                    async with httpx.AsyncClient() as client:
                        resp = await client.post(
                            settings.NVIDIA_ENDPOINT,
                            headers=headers,
                            json=payload,
                            timeout=timeout_seconds
                        )
                        if resp.status_code == 200:
                            data = resp.json()
                            msg = data["choices"][0]["message"]
                            content = (msg.get("content") or "").strip()
                            reasoning = (msg.get("reasoning_content") or "").strip()
                            final_answer = content if content else reasoning
                            if final_answer:
                                if model_name != primary_model:
                                    logger.info(f"Successfully synthesized response using frontier fallback model {model_name}.")
                                return final_answer

                        if resp.status_code == 429:
                            logger.warning(
                                f"NVIDIA NIM ({model_name}) key {masked} returned 429 rate limit. "
                                f"Instant failover to next key in pool ({attempt+1}/{num_keys})..."
                            )
                            continue

                        if resp.status_code in (404, 410):
                            logger.warning(
                                f"NVIDIA NIM model '{model_name}' returned status {resp.status_code} (model retired/unavailable). "
                                f"Skipping model immediately..."
                            )
                            break

                        logger.warning(
                            f"NVIDIA NIM ({model_name}) key {masked} returned status {resp.status_code}: {resp.text[:120]}. "
                            f"Instant failover to next key in pool ({attempt+1}/{num_keys})..."
                        )
                        if resp.status_code >= 500:
                            break

                except Exception as e:
                    if isinstance(e, (httpx.TimeoutException, httpx.ConnectError, httpx.NetworkError)):
                        logger.warning(
                            f"NVIDIA NIM ({model_name}) request timed out or network error on key {masked}: {e}. "
                            f"Immediately pivoting to next model in fallback chain..."
                        )
                        break
                    logger.error(
                        f"NVIDIA NIM ({model_name}) request failed on key {masked}: {e}. "
                        f"Instant failover to next key ({attempt+1}/{num_keys})..."
                    )

    api_key = settings.ANTHROPIC_API_KEY
    if api_key and api_key != "not-used" and api_key.startswith("sk-ant-"):
        # If valid Anthropic key is present, call Claude
        logger.info("Anthropic API key found. Calling Claude 3.5 Sonnet for deep reasoning...")
        headers = {
            "x-api-key": api_key,
            "anthropic-version": "2023-06-01",
            "content-type": "application/json"
        }
        payload = {
            "model": "claude-3-5-sonnet-20241022",
            "max_tokens": max_tokens,
            "system": system_prompt,
            "messages": [
                {"role": "user", "content": user_prompt}
            ]
        }
        try:
            async with httpx.AsyncClient() as client:
                resp = await client.post(
                    "https://api.anthropic.com/v1/messages",
                    headers=headers,
                    json=payload,
                    timeout=12.0
                )
                resp.raise_for_status()
                data = resp.json()
                return data["content"][0]["text"]
        except Exception as e:
            logger.error(f"Claude API failed: {e}")

    # Integrated Local Reasoning
    # If all remote endpoints are rate-limited or unavailable, returns the compiled prompt cleanly.
    logger.info("Operating in Integrated Local Reasoning fallback mode.")
    return (
        f"[LOCAL REASONING DELEGATED]\n"
        f"The system is currently delegating synthesis to the active agent environment.\n\n"
        f"--- START CONTEXT ---\n"
        f"SYSTEM ROLE: {system_prompt}\n\n"
        f"USER PROMPT / CONTEXT: {user_prompt}\n"
        f"--- END CONTEXT ---\n\n"
        f"Please provide the final synthesis based on the above prompts."
    )
