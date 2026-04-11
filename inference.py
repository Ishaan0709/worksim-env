from env import WorkEnv
from schemas import Action

env = WorkEnv()

total = 0

for _ in range(3):
    obs = env.reset()

    # simple logic (same as baseline)
    action = Action(output="spam")

    reward = env.step(action.dict())

    total += reward["score"]

print("Final Score:", total / 3)
