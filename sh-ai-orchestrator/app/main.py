from fastapi import FastAPI
from app.agents import Orchestrator

app = FastAPI(title="sh.ai - GenAI Hackathon Prototype")
orchestrator = Orchestrator()

@app.post("/execute")
async def execute_workflow(user_query: str):
    # This simulates the multi-step workflow requirement
    plan = await orchestrator.route_task(user_query)
    return {
        "user_query": user_query,
        "execution_plan": plan,
        "final_output": "Workflow initiated. Check your integrated tools."
    }