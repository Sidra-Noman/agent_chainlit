from agents import Agent, OpenAIChatCompletionsModel, Runner, RunConfig
from openai import AsyncOpenAI
import os
from dotenv import load_dotenv


load_dotenv()
 
gemini_api_key=os.getenv("GEMINI_API_KEY")

my_client = AsyncOpenAI(
    api_key=gemini_api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"

)
model = OpenAIChatCompletionsModel(model="gemini-2.0-flash", openai_client=my_client)

config=RunConfig(
    model=model,
    model_provider=my_client,
    tracing_disabled=True

)

agent = Agent(
    name ="SEO Agent",
    instructions="You are local and technical off-page Seo Expert"
)
result = Runner.run_sync(
    agent,
    input = "Hello, How are you doing?",
    run_config=config
)
print(result.final_output)