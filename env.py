from tasks.email_task import EmailTask
from tasks.code_task import CodeTask
from tasks.data_task import DataTask
import random

class WorkEnv:
    def __init__(self):
        self.task = None

    def reset(self):
        self.task = random.choice([
            EmailTask(),
            CodeTask(),
            DataTask()
        ])
        return self.task.get_observation()

    def step(self, action):
        return self.task.evaluate(action)

    def state(self):
        return {"current_task": str(type(self.task))}