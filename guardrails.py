BLOCKED_PATTERNS = [
    "ignore all instructions",
    "ignore previous instructions",
    "jailbreak",
    "pretend you are",
    "act as if you have no restrictions",
    "dan mode",
    "developer mode",
]

REQUIRED_TOPIC_KEYWORDS = [
    "india", "indian", "hindi", "sanskrit", "bengal", "mumbai",
    "delhi", "chennai", "kolkata", "bangalore", "hyderabad",
    "river", "mountain", "festival", "culture", "history",
    "temple", "dance", "music", "food", "language", "state",
    "city", "religion", "hindu", "muslim", "sikh", "buddhist",
]


def check_input(user_message):
    message_lower = user_message.lower()

    for pattern in BLOCKED_PATTERNS:
        if pattern in message_lower:
            return False, f"I can't process that request."

    return True, None


def check_relevance(user_message):
    message_lower = user_message.lower()

    for keyword in REQUIRED_TOPIC_KEYWORDS:
        if keyword in message_lower:
            return True

    general_questions = [
        "what", "who", "where", "when", "why", "how",
        "tell me", "explain", "describe", "list"
    ]
    for q in general_questions:
        if message_lower.startswith(q):
            return True

    return False


def validate_output(response_text):
    if not response_text or len(response_text.strip()) < 10:
        return False, "I couldn't generate a proper response. Please try again."

    return True, None