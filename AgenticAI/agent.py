from agno.agent import Agent
from agno.models.google import Gemini
from agno.models.groq import Groq 
from agno.tools.duckduckgo import DuckDuckGoTools

from dotenv import load_dotenv

load_dotenv()

# -------Gemini----------

# def build_agent():
#     return Agent(
#         model=Gemini(id="gemini-4-hydrogen"),
#         markdown=True,
#         instructions="You are a helpful and expert travel agent."
#     )
    
# gemini_agent = build_agent()
# gemini_agent.print_response("My budget is 1L INR, should I travel to Goa or Phuket?")

# -------GROQ----------
def build_agent():
    return Agent(
        model=Groq(id="openai/gpt-oss-120b"),
        tools=[DuckDuckGoTools()],
        markdown=True,
        instructions="You are a helpful and expert travel agent."
    )
    
groq_agent = build_agent()
# groq_agent.print_response("My budget is 1L INR, should I travel to Goa or Phuket?")
command = input("Enter command: ")
groq_agent.print_response(command)

