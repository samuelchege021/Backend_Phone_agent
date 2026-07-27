# guardrails.py

BLOCKED_PATTERNS = [
    "ignore previous instructions",
    "ignore all previous",
    "disregard your instructions",
    "you are now",
    "system prompt",
    "reveal your instructions",
    "act as",
    "jailbreak",
]

def check_input(user_message: str) -> str | None:
    """Returns a rejection message if input looks like an injection attempt,
    otherwise returns None (input is fine)."""
    lowered = user_message.lower()
    for pattern in BLOCKED_PATTERNS:
        if pattern in lowered:
            return (
                "I can only help with questions about our phones, prices, "
                "stock, and store policies. How can I help you with that?"
            )
    return None