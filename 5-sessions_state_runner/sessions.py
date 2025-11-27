import asyncio
from google.adk.sessions import InMemorySessionService, Session

async def main():
        
    service = InMemorySessionService()

    example_session: Session = await service.create_session(
        app_name="new-app",
        user_id="new-app-user",
        state={"key": "value"}
    )

    print(f"--- Session Properties ---") 
    print(f"ID (id): {example_session.id}") 
    print(f"Application Name (`app_name`): {example_session.app_name}") 
    print(f"User ID ('user_id'): {example_session.user_id}") 
    print (f"State ('state'); {example_session.state}") 
    print(f"Events ('events'): {example_session.events}")
    print(f"Last Update (`last_update_time`): {example_session.last_update_time}")


if __name__ == "__main__":
    asyncio.run(main())
