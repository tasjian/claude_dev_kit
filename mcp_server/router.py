
from fastapi import APIRouter, Request
from agents.claude_agent import claude_call

router = APIRouter()

@router.post("/task")
async def handle_task(request: Request):
    data = await request.json()
    agent = data.get("agent", "claude")
    task = data.get("task")
    context = data.get("context", {})
    full_prompt = f"{task}\nContext: {context}"
    response = claude_call(full_prompt)
    return {"response": response}
