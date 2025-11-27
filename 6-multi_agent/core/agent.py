from google.adk.agents import Agent
from google.adk.tools.agent_tool import AgentTool


from .constants import MODEL
from .prompts import INSTRUCTION


from .sub_agents.nerd_jokes_agent.agent import funny_nerd
from .sub_agents.news_agent.agent import news_analyst
from .sub_agents.stock_agent.agent import stock_analyst
from .tools.tools import get_current_time

root_agent = Agent(
    name="core",
    model=MODEL,
    description="Core agent",
    instruction= INSTRUCTION,
    sub_agents=[stock_analyst, funny_nerd],
    tools=[
        AgentTool(news_analyst),
        get_current_time,
    ],
)