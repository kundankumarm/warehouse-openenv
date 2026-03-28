from fastapi import FastAPI
from env import WarehouseEnv
from baseline import run_baseline
from tasks import TASKS

app = FastAPI()
env = WarehouseEnv()

@app.post("/reset")
def reset(task: str = "medium"):
    return env.reset(task)

@app.post("/step")
def step(action: dict):
    state, reward, done = env.step(action)
    return {"state": state, "reward": reward, "done": done}

@app.get("/state")
def state():
    return env.state()

@app.get("/tasks")
def tasks():
    return TASKS

@app.get("/baseline")
def baseline():
    return run_baseline()

@app.get("/grader")
def grader():
    return env.get_score()