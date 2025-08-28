# Exercise 2: Airline Seat Preference Agent (Intermediate-Advanced)
# Requirement: Build a dynamic instructions system for an airline booking agent that customizes responses based on seat_preference and travel_experience.

# Window + First-time: Explain window benefits, mention scenic views, reassure about flight experience Middle + Frequent: Acknowledge the compromise, suggest strategies, offer alternatives Any + Premium: Highlight luxury options, upgrades, priority boarding

# Context Fields: seat_preference (window/aisle/middle/any), travel_experience (first_time/occasional/frequent/premium)



from agents import Agent, Runner, RunContextWrapper
from connection import run_config

import asyncio
from pydantic import BaseModel

class Userdata(BaseModel):
    user_preference: str   # 'window', 'aisle', 'middle', 'any'
    travel_experience: str # 'first_time', 'occasional', 'frequent', 'premium'

# Example data
data = Userdata(
    user_preference="window",
    travel_experience="first_time",   # ✅ fixed underscore
)

def dynamic_instruction(ctx: RunContextWrapper[Userdata], agent: Agent):
    print("DEBUG CALLED WITH:", ctx.context)  # 🟢 Debug

    if ctx.context.user_preference == 'window' and ctx.context.travel_experience == "first_time":
        return (
            "Highlight the benefits of a window seat like scenic views. "
            "Reassure the traveler about their first flight and explain calmly."
        )
    elif ctx.context.user_preference == 'middle' and ctx.context.travel_experience == "frequent":
        return (
            "Acknowledge that the middle seat is not ideal, "
            "suggest strategies like early check-in or upgrade options, "
            "and provide practical alternatives."
        )
    elif ctx.context.user_preference == 'any' and ctx.context.travel_experience == "premium":
        return (
            "Emphasize premium travel perks such as luxury seating, "
            "priority boarding, lounge access, and upgrade options."
        )
    else:
        return "Provide general helpful advice about seat selection and travel experience."

booking_agent = Agent(
    name="booking_agent",
    instructions=dynamic_instruction,
)

async def main():
    result = await Runner.run(
        starting_agent=booking_agent,
        input="I want to book a flight seat.",
        context=data,
        run_config=run_config,
    )
    print("FINAL OUTPUT:", result.final_output)

if __name__ == "__main__":
    asyncio.run(main())
