from google.adk.agents import Agent
from google.adk.code_executors import BuiltInCodeExecutor
from google.adk.tools import google_search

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
    #This code_executor totally depends on the prompt that is provided, if I have give a particular prompt that you are a math bot, it will 
    #revoles around maths and if I asked the agent to be a english tutor it will be your english tutor as well.
    code_executor=BuiltInCodeExecutor()
    # tools=[google_search],
    # tools=[get_current_date]
)
