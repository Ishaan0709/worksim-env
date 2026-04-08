def grade_email(text):
    return 1.0 if "spam" in text.lower() else 0.0