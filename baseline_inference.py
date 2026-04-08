from env import WorkEnv

env = WorkEnv()

total = 0

for _ in range(3):
    obs = env.reset()

    # Fake response (no API needed)
    action = {"output": "spam"}

    reward, done, _ = env.step(action)
    total += reward["score"]

print("Final Score:", total / 3)