import os
from dotenv import load_dotenv

from langchain.agents import create_agent
from langchain_openai import ChatOpenAI

from Custom_tool.tool import get_weather

load_dotenv()

# Initialize LLM
llm = ChatOpenAI(
    model="deepseek/deepseek-chat",
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    temperature=0
)

# Create AI Agent
agent = create_agent(
    model=llm,
    tools=[get_weather],
    system_prompt="""
    You are a helpful AI assistant.

    Whenever the user asks about weather or temperature
    in a city, call the get_weather tool.

    Never guess weather information.
    Explain the result in simple language.
    """
)

# Chat loop
# while True:
#     question = input("\nYou: ")

#     if question.lower() in ["exit", "quit"]:
#         print("Goodbye!")
#         break

#     response = agent.invoke({
#         "messages": [
#             {"role": "user", "content": question}
#         ]
#     })

#     print("\nAI:", response["messages"][-1].content)
def get_agent_response(question: str):

    response = agent.invoke({
        "messages": [
            {
                "role": "user",
                "content": question
            }
        ]
    })

    return response["messages"][-1].content