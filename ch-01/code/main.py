import asyncio
from picoagents import Agent
from picoagents.llm import OpenAIChatCompletionClient
from picoagents.orchestration import RoundRobinOrchestrator
from picoagents.termination import MaxMessageTermination, TextMentionTermination

import os
from dotenv import load_dotenv



# Load variables from .env file
load_dotenv()


client = OpenAIChatCompletionClient(
    model="groq/compound",
    api_key=os.environ["GROQ_API_KEY"],
    base_url="https://api.groq.com/openai/v1"
    )


# Create a haiku 
poet = Agent(
    name="poet",
    description="Haiku poet.",
    instructions="You are a haiku poet.",
    model_client=client
    )


critic = Agent(
    name="critic",     
    description="Poetry critic who provides constructive feedback on haikus.",     
    instructions=(
        "You are a haiku critic. "
        "When you see a haiku, provide 2-3 specific, actionable "
        "suggestions for improvement. "
        "Be constructive and brief. "
        "If satisfied with the haiku, respond with 'APPROVED'."
    ),
    model_client=client
    )

termination = MaxMessageTermination(16) | TextMentionTermination(text= "APPROVED")


orchestrator = RoundRobinOrchestrator(
    agents=[poet, critic],
    termination=termination,
    max_iterations=8
)


