from google.adk.agents import Agent
from google.adk.code_executors import BuiltInCodeExecutor
# from google.adk.tools import google_search

from datetime import datetime

from .constants import MODEL
from .prompts import INSTRUCTION


def get_current_date() -> dict:
    return {"current_date": datetime.now().strftime("%Y-%m-%d")}

root_agent = Agent(
    name="tools_agent",
    model= MODEL,
    description="An agent that uses tools to answer user queries.",
    instruction=INSTRUCTION,
    code_executor=BuiltInCodeExecutor()
    # tools=[google_search],
    # tools=[get_current_date]
)
