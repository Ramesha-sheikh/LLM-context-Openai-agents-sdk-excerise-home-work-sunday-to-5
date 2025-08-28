# Exercise 3: Travel Planning Assistant (Intermediate-Advanced)
# Requirement: Build a dynamic instructions system for a travel planning agent that 
# customizes recommendations based on trip_type and traveler_profile.

# Adventure + Solo: Suggest exciting activities, focus on safety tips, recommend
# social hostels and group tours for meeting people. 
# Cultural + Family: Focus on educational attractions, kid-friendly museums, 
# interactive experiences, family accommodations. 
# Business + Executive: Emphasize efficiency, airport proximity,
# business centers, reliable wifi, premium lounges. 
# Medical + Student/Doctor: Highlight hospital proximity, study/exchange tips,
# networking, and professional etiquette.

from agents import Agent, Runner, RunContextWrapper
from connection import run_config

import asyncio
from pydantic import BaseModel

class Userdata(BaseModel):
    trip_type: str          # 'adventure', 'cultural', 'business', 'medical'
    traveler_profile: str   # 'solo', 'family', 'executive', 'student', 'doctor'

# Example data
data = Userdata(
    trip_type="adventure",
    traveler_profile="solo",
)

def dynamic_instruction(ctx: RunContextWrapper[Userdata], agent: Agent):
    print("DEBUG CALLED WITH:", ctx.context)  # 🟢 Debug

    if ctx.context.trip_type == "adventure" and ctx.context.traveler_profile == "solo":
        return (
            "Suggest exciting adventure activities such as trekking or rafting. "
            "Include safety tips, recommend social hostels, and group tours to meet new people."
        )
    elif ctx.context.trip_type == "cultural" and ctx.context.traveler_profile == "family":
        return (
            "Focus on cultural and educational attractions, kid-friendly museums, "
            "interactive experiences, and family-oriented accommodations."
        )
    elif ctx.context.trip_type == "business" and ctx.context.traveler_profile == "executive":
        return (
            "Emphasize efficiency and convenience: recommend hotels near airports, "
            "business centers with reliable wifi, premium lounges, and fast transfers."
        )
    elif ctx.context.trip_type == "medical" and ctx.context.traveler_profile in ["student", "doctor"]:
        return (
            "Highlight proximity to hospitals and medical centers, suggest quiet accommodations for study/rest, "
            "and recommend networking or professional exchange opportunities with local healthcare institutions."
        )
    else:
        return "Provide general travel planning tips suitable for most travelers."

booking_agent = Agent(
    name="travel_planning_agent",
    instructions=dynamic_instruction,
)

async def main():
    result = await Runner.run(
        starting_agent=booking_agent,
        input="Help me plan my trip.",
        context=data,
        run_config=run_config,
    )
    print("FINAL OUTPUT:", result.final_output)

if __name__ == "__main__":
    asyncio.run(main())
