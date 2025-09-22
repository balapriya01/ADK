from google.adk.agents import Agent

from .constants import MODEL
from .prompts import INSTRUCTION

root_agent = Agent(
    name="greet_agent",
    model= MODEL,
    description="An agent that greets the user.",
    instruction=INSTRUCTION
)