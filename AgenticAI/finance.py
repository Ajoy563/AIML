from agno.agent import Agent
from agno.models.google import Gemini
from agno.models.groq import Groq 

from agno.tools.duckduckgo import DuckDuckGoTools
from agno.tools.yfinance import YFinanceTools
from agno.tools.websearch import WebSearchTools

from dotenv import load_dotenv

load_dotenv()

def build_agent():
    return Agent(
        model=Groq(id="openai/gpt-oss-120b"),
        tools=[DuckDuckGoTools(), YFinanceTools(), WebSearchTools()],
        markdown=True,
        description="You are an investment analyst that researches stock prices, analyst recommendations, and stock fundamentals.",
        instructions=["Use given tools whenever possible. Format your response using markdown and use tables to display data where possible."],
        debug_mode=True
    )
    
groq_agent = build_agent()
command = input("Enter command: ")
groq_agent.print_response(command)
# Share the NVDA stock price and analyst recommendations
# Share the MSFT stock price and analyst recommendations

