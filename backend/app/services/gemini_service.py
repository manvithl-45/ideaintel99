"""Google Gemini API client with structured JSON output and controlled retry."""

import json
import logging
import re
from typing import Any, Dict, Optional

import httpx

from ..config import get_settings
from ..prompts.templates import SYSTEM_GUARDRAILS

logger = logging.getLogger(__name__)

GEMINI_ENDPOINT_TEMPLATE = (
    "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
)


def _strip_code_fences(raw: str) -> str:
    cleaned = raw.strip()
    cleaned = re.sub(r"^```(?:json)?\s*", "", cleaned)
    cleaned = re.sub(r"\s*```$", "", cleaned)
    return cleaned.strip()


async def generate_structured_json(
    prompt: str,
    temperature: float = 0.2,
    max_retries: int = 1,
) -> Optional[Dict[str, Any]]:
    """
    Call Gemini API requesting JSON output. Retries once on malformed JSON.
    Returns None if API key is missing or all attempts fail.
    """
    settings = get_settings()
    if not settings.has_live_ai:
        return None

    url = GEMINI_ENDPOINT_TEMPLATE.format(model=settings.gemini_model)
    headers = {
        "Content-Type": "application/json",
        "x-goog-api-key": settings.gemini_api_key,
    }

    current_prompt = prompt
    async with httpx.AsyncClient(timeout=settings.api_timeout_seconds) as client:
        for attempt in range(max_retries + 1):
            try:
                payload = {
                    "system_instruction": {"parts": [{"text": SYSTEM_GUARDRAILS}]},
                    "contents": [{"role": "user", "parts": [{"text": current_prompt}]}],
                    "generationConfig": {
                        "temperature": temperature,
                        "responseMimeType": "application/json",
                    },
                }
                resp = await client.post(url, headers=headers, json=payload)
                resp.raise_for_status()
                body = resp.json()
                candidates = body.get("candidates", [])
                if not candidates:
                    logger.warning("Gemini returned no candidates on attempt %d", attempt + 1)
                    continue
                text = (
                    candidates[0]
                    .get("content", {})
                    .get("parts", [{}])[0]
                    .get("text", "")
                )
                parsed = json.loads(_strip_code_fences(text))
                if isinstance(parsed, dict):
                    return parsed
            except json.JSONDecodeError:
                logger.warning("Gemini returned malformed JSON on attempt %d", attempt + 1)
                current_prompt = (
                    f"{prompt}\n\nIMPORTANT: Your previous response was not valid JSON. "
                    "Return ONLY a single valid JSON object with no markdown or commentary."
                )
            except Exception as exc:
                logger.warning("Gemini API error on attempt %d: %s", attempt + 1, type(exc).__name__)
                break

    return None
