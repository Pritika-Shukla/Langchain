# from dotenv import load_dotenv
# from langchain.agents import create_agent

# # Load environment variables from .env file
# load_dotenv()

# def get_weather(city: str) -> str:
#     """Get weather for a given city."""
#     return f"It's always sunny in {city}!"

# agent = create_agent(
#     model="gpt-4o-mini",
#     tools=[get_weather],
#     system_prompt="You are a helpful assistant",
# )

# # Run the agent
# result = agent.invoke(
#     {"messages": [{"role": "user", "content": "what is the weather in sf"}]}
# )
# print(result["messages"][-1].content)


# Dynamic Model
# from langchain_openai import ChatOpenAI
# from langchain.agents import create_agent
# from dotenv import load_dotenv
# from langchain.agents.middleware import wrap_model_call, ModelRequest, ModelResponse
# from langchain.tools import tool
# load_dotenv()
# basic_model = ChatOpenAI(model="gpt-4o-mini")
# advanced_model= ChatOpenAI(model="gpt-4o")

# @tool
# def get_weather(city: str) -> str:
#     """Get weather for a given city."""
#     return f"It's always sunny in {city}!"

# @wrap_model_call
# def dynamic_model_selection( request:ModelRequest, handler)-> ModelResponse:
#     '''Choose the model based on conversation complexity'''
#     message_count=len(request.state["messages"])

#     if(message_count >10):
#         model=advanced_model
#     else:
#         model=basic_model
#     return handler(request.override(model=model))        

# agent= create_agent(
#     model=basic_model,
#     tools=[get_weather],
#     middleware=[dynamic_model_selection]
# )
# result = agent.invoke(
#     {"messages": [{"role": "user", "content": "what is the weather in sf "}]}
# )

# print(result["messages"][-1].content)


# ToolStrategy
from pydantic import BaseModel
from langchain.agents import create_agent
from langchain.agents.structured_output import ToolStrategy
from dotenv import load_dotenv
from langchain.tools import tool

load_dotenv()
class ContactInfo(BaseModel):
    name:str
    age: int
    email: str

@tool
def search_tool(text: str):
    """Extract contact info from text"""
    return text

agent =create_agent(
    model="gpt-4o-mini",
    tools=[search_tool],
    response_format=ToolStrategy(ContactInfo)
)

result= agent.invoke({
    "messages": [{"role": "user", "content": "Extract contact info from: John Doe, john@example.com, (555) 123-4567"}]
})

print(result["structured_response"])