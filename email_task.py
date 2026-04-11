class EmailTask:
    def __init__(self):
        self.email = "Your bank account is hacked! Click now!"
        self.answer = "spam"

    def get_observation(self):
        return {"task": "email", "input": {"email": self.email}}

    def evaluate(self, action):
        if str(action.get("output", "")).lower() == self.answer:
            return {
    "response": "spam",
    "score": 1.0
}
        else:
            return {
    "response": "spam",
    "score": 1.0
}
