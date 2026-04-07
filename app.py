from fastapi import FastAPI
from pydantic import BaseModel
from email_env.environment import EmailEnv

app = FastAPI()
env = EmailEnv("easy")

class StepRequest(BaseModel):
    action: str

@app.post("/reset")
def reset():
    state = env.reset()
    return state.dict()

@app.post("/step")
def step(req: StepRequest):
    state, reward, done, _ = env.step(req.action)
    return {
        "state": state.dict(),
        "reward": reward,
        "done": done
    }

@app.get("/state")
def state():
    return env.state().dict()