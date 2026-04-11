class CodeTask:
    def __init__(self):
        self.code = "def divide(a, b): return a / b"

    def get_observation(self):
        return {"task": "code", "input": {"code": self.code}}

    def evaluate(self, action):
        text = action["output"].lower()

        score = 0.0
        if "zero" in text:
            score += 0.5
        if "if b" in text:
            score += 0.5

        return {
    "response": text,
    "score": score
}
