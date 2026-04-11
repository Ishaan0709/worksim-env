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
    result = self.task.evaluate(action)

    if isinstance(result, dict):
        return result
    else:
        return {
            "response": str(result),
            "score": 1.0
        }
    def state(self):
        return {"current_task": str(type(self.task))}
