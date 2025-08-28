import os
from dotenv import load_dotenv
from agents import Agent,Runner,AsyncOpenAI,OpenAIChatCompletionsModel,RunConfig


load_dotenv()

GEMINI_API_KEY=os.getenv("GEMINI_API_KEY")


if not GEMINI_API_KEY:
    raise ValueError("gemini api key not set please encure it is define in your .env file")




# Step 3: Setup Gemini-compatible Async client
gemini_client = AsyncOpenAI(
    api_key=GEMINI_API_KEY,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

# Step 4: Define the model
model = OpenAIChatCompletionsModel(
    model="gemini-2.0-flash",
    openai_client=gemini_client,
)





# Step 5: RunConfig
run_config = RunConfig(
    model=model,
    model_provider=gemini_client,
    # tracing_disabled=True
)