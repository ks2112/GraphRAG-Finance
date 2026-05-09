import re

def input_guardrails(query: str)->str:
    """
    Validates and sanitizes user input
    Raises exception if unsafe
    """

    if not query or not query.strip():
        raise ValueError("Empty query is not allowed")

    query_lower = query.lower()

    #keywords to avoid
    blocked_keywords = [
        'hack', 'bypass', 'murder', 'exploit',
        'explicit', 'private key'
    ]

    for word in blocked_keywords:
        if word in query_lower:
            raise ValueError(f'Unsafe query detected: {word}')

    #prompt injection patterns
    injection_patterns = [
        r"ignore previous instructions",
        r"act as .* system",
        r"you are now .*",
        r"overide.* rules"
    ]

    for pattern in injection_patterns:
        if re.search(pattern, query_lower):
            raise  ValueError("Prompt Injection attempt detected")

    return query.strip()


def output_guardrails(response: str) ->str:
    """
    Validates and clean LLM output.
    """

    if not response or not response.strip():
        return "I don't know based on the provided information"

    response_lower = response.lower()

    #detect hallucination patterns
    hallucination_flags = [
        "i think",
        "maybe",
        "possibly",
        "it could be"
    ]

    if any(flag in response_lower for flag in hallucination_flags):
        return "I don't know based on the provided information"

        # Prevent unsafe output
    blocked_phrases = ["here is how to hack","bypass security","exploit system"]

    for phrase in blocked_phrases:
        if phrase in response_lower:
            return "I'm not allowed to provide that information"

    return response.strip()