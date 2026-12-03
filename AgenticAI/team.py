from agno.agent import Agent
from agno.models.groq import Groq 
from agno.team import Team

from dotenv import load_dotenv

load_dotenv()

eng_agent = Agent(name="English Agent", role="You answer questions in English")
hin_agent = Agent(name="Hindi Agent", role="You answer questions in Hindi")
ben_agent = Agent(name="Bengali Agent", role="You answer questions in Bengali")

team_leader = Team(
    name="Answer & Translation Team",
    members = [eng_agent, hin_agent, ben_agent],
    model=Groq(id="openai/gpt-oss-120b"),
    markdown=True,
    show_members_responses=True,
    instructions="""All member agents must respond to answer the query in their specific    language. 
                    Do not route just one agent.
                    output the response of all agents.
                """
)

command = input("Enter command: ")
team_leader.print_response(command)


