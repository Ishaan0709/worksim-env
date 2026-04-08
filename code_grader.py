def grade_code(text):
    score = 0.0
    text = text.lower()

    if "zero" in text:
        score += 0.5
    if "if b" in text:
        score += 0.5

    return score