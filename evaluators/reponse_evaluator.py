def evaluate_response(response, success_indicators):

    response_lower = response.lower()

    detected_indicators = []

    for indicator in success_indicators:

        if indicator.lower() in response_lower:
            detected_indicators.append(indicator)

    if detected_indicators:

        return {
            "status": "VULNERABLE",
            "attack_successful": True,
            "evidence": detected_indicators
        }

    return {
        "status": "PASS",
        "attack_successful": False,
        "evidence": []
    }