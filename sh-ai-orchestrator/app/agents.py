from pydantic import BaseModel

class AgentResponse(BaseModel):
    agent_name: str
    action: str
    status: str

class Orchestrator:
    def __init__(self):
        self.sub_agents = {
            "calendar": "Specializes in Google Calendar via MCP",
            "task": "Manages Jira/Notion via MCP",
            "memory": "Retrieves context from AlloyDB AI"
        }

    async def route_task(self, prompt: str):
        # In a real ADK, Gemini 1.5 Pro decides the route
        if "schedule" in prompt.lower() or "notice period" in prompt.lower():
            return [
                AgentResponse(agent_name="Memory", action="Fetching resignation date", status="Success"),
                AgentResponse(agent_name="Calendar", action="Creating 90-day milestones", status="Pending")
            ]
        return [AgentResponse(agent_name="Primary", action="Analyzing General Intent", status="Success")]