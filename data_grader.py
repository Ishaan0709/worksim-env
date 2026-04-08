def grade_data(text):
    score = 0.0
    text = text.lower()

    if "20" in text:
        score += 0.5
    if "22" in text:
        score += 0.5

    return score