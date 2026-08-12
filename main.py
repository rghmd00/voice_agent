import os
from dotenv import load_dotenv
from livekit import agents  #type: ignore
from livekit.agents import Agent, JobContext, WorkerOptions, cli    #type: ignore
from livekit.plugins import elevenlabs, openai, silero  #type: ignore

# Load environment variables (LIVEKIT_URL, LIVEKIT_API_KEY, LIVEKIT_API_SECRET)
load_dotenv(dotenv_path=".env.local")


class Assistant(Agent):

    def __init__(self) -> None:
        super().__init__(
            instructions="You are a helpful voice assistant.",
            stt=openai.STT(),
            llm=openai.LLM(model="gpt-4o"),
            tts=elevenlabs.TTS(),
            vad=silero.VAD.load(),
        )


async def entrypoint(ctx: JobContext):
    await ctx.connect()
    assistant = Assistant()
    # Handle incoming audio session...


if __name__ == "__main__":
    # Uses LiveKit's standard CLI worker runner
    cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint))