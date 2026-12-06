import google.generativeai as genai
import os
import json
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key = os.getenv("GEMINI_API_KEY"))

VALID_CATEGORIES = {"network", "access", "software_bug", "hardware", "other"}
VALID_PRIORITIES = {"low", "medium", "high", "critical"}

def classify_ticket(title: str, description: str) -> dict:
    """
    Calls Gemini to classify a ticket.
    Returns {"category": str, "priority": str}
    Raises ValueError on parse failure
    """

    model = genai.GenerativeModel("gemini-3.5-flash-lite")

    prompt = f"""You are an IT support ticket classifier.

Ticket Title: {title}
Ticket Description: {description}

Return ONLY a JSON object with exactly these two fields (no markdown, no explanation):
{{
    "category": "<network | access | software_bug | hardware | other>",
    "priority": "<low | medium | high | critical>"
}}

Rules:
- critical: production down, data loss, security breach
- high: major feature broken, multiple users affected
- medium: partial loss, one user affected
- low: minor inconvenience, cosmetic issue, question

- network: VPN, WiFi, DNS, connectivity
- access: login, permissions, password reset
- software_bug: app crash, wrong output, feature broken
- hardware: physical device, printer, monitor, keyboard
- other: requests, general queries"""

    try: 
        response = model.generate_content(prompt)
        raw = response.text.strip()

        # Strip markdown code fences if Gemini wraps in ```json ... ```
        if raw.startswith("```"):
            parts = raw.split("```")
            raw = parts[1] if len(parts) > 1 else raw
            if raw.startswith("json"):
                raw = raw[4:]
        raw = raw.strip()

        result = json.loads(raw)


        # Sanitize — never trust raw LLM output directly
        if result.get("category") not in VALID_CATEGORIES:
            result["category"] = "other"
        if result.get("priority") not in VALID_PRIORITIES:
            result["priority"] = "medium"

        return result

    except json.JSONDecodeError:
        raise ValueError(f"Gemini returned non-JSON: {raw[:200]}")
    except Exception as e:
        raise ValueError(f"Gemini call failed: {str(e)}")
    