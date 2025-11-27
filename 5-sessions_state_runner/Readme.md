Agenda:
To understand how to take full control over the agent's memory and execution flow

# Session

A session has state, a state is something where you can store all sorts of info and a dictionary where you can have keys and values
Apart from state we, have have events, its like a message history between the user and the agent, its not only about the conversation, there's more to it, there is also tool calling and agent responses. 

Outside of that sessions have additional info such as :  id, app_name, user_id, last_update_time 
A stateful chat history --- sessions

Types of sessions:
1. InmemorySessionService
    This means as soon as we close our application, our data is vanished, and for next time a new session will be created.
2. DatabaseSessionService
    Storing our data to database,sessions are preserved
3. VertexAISessionService
    If you want to store your sessions in the cloud and not on your local computer, then vertex AI is the easiest way to do it.


# Runner
Everything connects inside Runner.
A Runner is a collection of two pieces of information, your agents and your sessions

A quick go through of how runner works under the hood

1. User Message : What do I need to study to become a lawyer
User sends a message, then the first thing it does is looking up for the sessions for that particular user, if any chat history exists or not.
2. Sessions :  Looks up for sessions for that particular user.
3. Agents: From sessions, it provides all the contexts to the agent, and then that particular agent (suppose a Q&A agent) knows that ok, this is the user, he asked this particular question few days back, this that wagera wagera. Then the agent says that I am not responsible to answer back your questions, then it gives the control to the agent that can do  that particular task that the user has asked for.
4. Agent : The main agent, it has two options, will go to tools if it contains to provide the response and from their it will pass on the request to our LLm (eg: Gemini)

Agent <---> LLM || Agent <---> Tools

5. Tools and LLms
6. Update the session : On return, we will update the sessions with new event details and state
7. Agent Response : The final agent's response.

A combination of all the raw ingredients needed to generate responses for our users
Raw ingredients : Agents and Sessions, it combine them together and to help generate intelligent reposnes



------ Why I haven't implemented anything with Runner in the code -------

The Runner isn't needed because the adk web server takes over its job.

## What the Runner Does
The Runner is a tool designed to execute an agent for a single, self-contained interaction directly within a Python script.

It's perfect for:

Automated testing: Running predefined inputs to check for expected outputs.
Backend processes: Integrating the agent into a larger, non-interactive application.
Programmatic control: When you need to manage the conversation loop yourself within your own code.


## How adk web Replaces It
The adk web command launches a persistent, interactive web server. This server runs continuously in the background, waiting for user input from the browser-based chat interface.

When you use adk web, the server itself handles all the tasks that the Runner would have:

It manages the user session automatically.

It listens for new messages sent from the chat UI.

It invokes the agent with the new message.

It streams the agent's response back to the UI.

In short, adk web provides the entire interactive environment, so you don't need the Runner to manually trigger each turn of the conversation. The server becomes the "runner" for the whole application.



























A Session is essentially a stateful chat history. It's a container that holds everything about a specific conversation with a user. Every time you chat with an agent, a unique session is created to track that interaction.


A session primarily contains two pieces of information:

1. Events: This is a list of all interactions that have occurred between the user and the agent. This includes user messages, agent responses, tool calls, and tool results. It's the complete transcript of the conversation.

2. State: This is a flexible dictionary (key: value pairs) where you can store any information relevant to the session.

Additionally, a session has metadata to help you find and manage it later, such as:
1. session_id: A unique identifier for the conversation.
2. ser_id: The ID of the user in the session.
3. app_name: The name of the application the session belongs to.

# State
State is the memory of your agent within a specific session.This is what allows your agent to remember things across multiple turns of a conversation.


