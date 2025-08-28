from agents import Agent, Runner, RunContextWrapper
from connection import run_config

import asyncio
from pydantic import BaseModel

class Userdata(BaseModel):
    user_type: str   # "Patient" | "MedicalStudent" | "Doctor"
    query: str       # User ka actual medical question

data = Userdata(
    user_type="Patient",
    query="I have chest pain when I walk fast",
)

def dynamic_instruction(ctx: RunContextWrapper[Userdata], agent: Agent):
    if ctx.context.user_type == "Patient":
        return (
            "Use simple, non-technical language. "
            "Explain medical terms in everyday words. "
            "Be empathetic and reassuring."
        )
    elif ctx.context.user_type == "Medical Student":
        return "Use moderate medical terminology with explanations. Include learning opportunities."
    elif ctx.context.user_type == "Doctor":
        return (
            "Use full medical terminology, abbreviations, and clinical language. "
            "Be concise, professional, and to the point."
        )
    else:
        return "Be clear and informative."

agent = Agent(
    name="Medical agent",
    instructions=dynamic_instruction,
    
)

async def main():
    result = await Runner.run(
        starting_agent=agent,
        input=data.query,
        context=data ,  # ✅ FIX: pass context here
        run_config=run_config,   # ✅ Gemini config use ho rahi

    )
    print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())
