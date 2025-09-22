from google.adk.agents import Agent
from pydantic import BaseModel, Field

from .constants import MODEL
from .prompts import INSTRUCTION

class CalendarEvent(BaseModel):
    date: str = Field(description="Date of the event in YYYY-MM-DD format")
    time: str = Field(description="Time of the event in HH:MM format")
    description: str = Field(description="Description of the event in detail")
    with_whom: str = Field(description="Person involved in the event")


root_agent = Agent(
    name="calender_agent",
    model= MODEL,
    description="Generayte a calendar event in structured format on user's input.",
    instruction=INSTRUCTION,
    output_schema=CalendarEvent,
    output_key="calender_event_details"
    
)
