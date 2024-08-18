# run.py - Main entrypoint to launch the assistant
import asyncio
from main import CryptoAssistantOrchestrator

async def start_app():
    orchestrator = CryptoAssistantOrchestrator()
    await orchestrator.start()

if __name__ == "__main__":
    try:
        asyncio.run(start_app())
    except (KeyboardInterrupt, SystemExit):
        print("Application stopped.")
