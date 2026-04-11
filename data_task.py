class DataTask:
    def __init__(self):
        self.data = '[{"name":"Ishaan","age":"20"},{"name":"Riya","age":"twenty"}]'

    def get_observation(self):
        return {
            "task": "data",
            "input": {"data": self.data}
        }

    def evaluate(self, action):
        text = str(action.get("output", "")).lower()

        score = 0.0

        if "20" in text:
            score += 0.5

        if "22" in text:
            score += 0.5

        return {
    "response": text,
    "score": score
}
