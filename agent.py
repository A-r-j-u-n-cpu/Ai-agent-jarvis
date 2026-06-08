from dotenv import load_dotenv

from instruction import Agent_instructions, Agent_response
from livekit import agents
from livekit.agents import AgentSession, Agent, RoomInputOptions
from livekit.plugins import (
    google,
    noise_cancellation,
)
load_dotenv()


class Assistant(Agent):
    def __init__(self) ->None:
        super().__init__(instructions = Agent_instructions)


async def entrypoint(ctx: agents.JobContext):
    session = AgentSession(
        llm= google.beta.realtime.RealtimeModel(
        model= "gemini-2.5-flash-native-audio-preview-12-2025",
        voice= "Puck",
        temperature= 0.8,
        instructions = Agent_instructions,
        )
    )
    await session.start(
        room=ctx.room,
        agent=Assistant(),
        room_input_options=RoomInputOptions(
            noise_cancellation= noise_cancellation.BVC(),
        ),

    )

    await ctx.connect()

    await session.generate_reply(
        instructions=Agent_response
    )


if __name__ == "__main__":
    agents.cli.run_app(agents.WorkerOptions(entrypoint_fnc=entrypoint))
