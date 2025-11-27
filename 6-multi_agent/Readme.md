
## Multi Agent ##

# Root Agent #
# Sub Agents # ---> Financial Agent, Stock Agent, News Agent
# Tools for particular sub agents #
[Financial_Agent] : [Fiananial_Tool]
[Stock_Agent] : [Stock_Tool]
[News_Agent] : [News_Tool]


Suppose you have a root agent, this root agent is uasually consider the delegator, and is responsible of delegating tasks to sub agents, basically the entry point of the program.

Suppose you pass in a query that How's the stock market today?, the root agent is going to look at the description of its sub agents, and figure out which one is best sutiable to answer the user's query, and once the root agent figures out to whom it should delatge the task to then it moves out of the picture. It delates all the responsiblity to the sub agent which takes control over and then the sub agent looks up for the tools it has and find out the best tool to answer the user's query. For now it has something known as stock_tool that reverts back with a response.

<font color="red">
Disclaimer: You cannot use Built-in tools within a sub-agent, like google_search, code_execution, or something like vertex_searchai.
</font>

If you want to use them you need to have them as an [AgentTool] beside sub agents.

https://google.github.io/adk-docs/tools/function-tools/#agent-tool

It's important to distinguish an Agent-as-a-Tool from a Sub-Agent.

Agent-as-a-Tool: When Agent A calls Agent B as a tool (using Agent-as-a-Tool), Agent B's answer is passed back to Agent A, which then summarizes the answer and generates a response to the user. Agent A retains control and continues to handle future user input.

Sub-agent: When Agent A calls Agent B as a sub-agent, the responsibility of answering the user is completely transferred to Agent B. Agent A is effectively out of the loop. All subsequent user input will be answered by Agent B.