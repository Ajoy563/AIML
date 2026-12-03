from agno.agent import Agent
from agno.models.google import Gemini
from agno.models.groq import Groq 

from agno.db.sqlite import SqliteDb
from rich.pretty import pprint

from dotenv import load_dotenv

load_dotenv()

db = SqliteDb(db_file="agno.db")
db.clear_memories()

def build_agent():
    return Agent(
        db=db,
        model=Groq(id="openai/gpt-oss-120b"),
        markdown=True,
        add_history_to_context=True,
        update_memory_on_run = True
    )
    
groq_agent = build_agent()
user_id = "dasajoy661@gmail.com"
groq_agent.print_response("I am Ajoy and I am a Data Analyst.", user_id = user_id)
groq_agent.print_response("Who am I?", user_id=user_id)

memories = groq_agent.get_user_memories(
    user_id = user_id
)
print("MEMORIES: ")
pprint(memories)