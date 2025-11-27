LiteLLM 

It is a free library that we can use, that handles all the complexcities of working with different models like open AI, claude, llama, handles complexicites with each one of them and gives us one single library to interact with all of these different models 

LiteLLM is a Python library that simplifies using over 100 different Large Language Models (LLMs) like those from OpenAI, Anthropic (Claude), Cohere, and open-source models like Llama.

Its main purpose is to provide a unified interface. Instead of writing different code to call each model's unique API.

The first technology we're going to be using to connect our ADK agents to all sorts of different models is Light LLM. And in case you haven't heard of Light LM before, it is a free library that you can use that handles all the complexities of working with different models like OpenAI, Claude, Llama. It handles all the complexities with each one of them and gives us one nice library to interface with all of these different models. So, here's just a quick example of what it looks like to work with Light LLM. So as you can see like I said it is a package but under the hood all it's doing is you pass in a model.

So OpenAI claude whatever model you want to use you pass it in right here and then you just pass in a message. So that's the first technology we're going to be using cuz ADK actually imports light LLM.

The next technology we're going to use is Open Router. Now, Open Router is a tool that allows us to purchase tokens that can be used for any model. So, it is basically one tool that allows you to connect to OpenAI, Claude and these are actually to make requests over to the different servers. So, you can look up any model that you want. 

So, since we are using open router, 

#https://docs.litellm.ai/docs/providers/openrouter

model = litellm(
    model = "openrouter/openai/gpt-version",
    api_key = "your_api_key"
)

now in place of using model from the constants.py, we can now access model from litellm.
