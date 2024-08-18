"""
End-to-End Orchestrator for NLP-Driven Cryptocurrency Assistant.
Coordinates voice-to-text queue and SpaCy NLP intent engine.
"""
import asyncio
from concurrent.futures import ThreadPoolExecutor
from front_end.audio_capture import AudioCaptureEngine
from model.nlp_engine import NLPPipeline

class CryptoAssistantOrchestrator:
    def __init__(self):
        self.audio_engine = AudioCaptureEngine()
        self.nlp_engine = NLPPipeline()
        self.audio_queue = asyncio.Queue()
        self.executor = ThreadPoolExecutor(max_workers=2)

    async def start(self):
        """
        Initializes components and starts parallel pipelines.
        """
        await self.nlp_engine.initialize()
        self.audio_engine.calibrate_microphone()
        
        # Start production and consumption tasks
        producer = asyncio.create_task(self.voice_capture_loop())
        consumer = asyncio.create_task(self.intent_recognition_loop())
        
        await asyncio.gather(producer, consumer)

    async def voice_capture_loop(self):
        """
        Continuously captures and transcribes spoken audio, inserting into queue.
        """
        print("[System] Voice capture loop active.")
        while True:
            audio = await self.audio_engine.capture_live_audio_async(self.executor)
            if audio:
                text = await self.audio_engine.transcribe_audio_async(audio, self.executor)
                if text.strip():
                    await self.audio_queue.put(text)

    async def intent_recognition_loop(self):
        """
        Pulls text from queue, parses intent, and writes output to console.
        """
        print("[System] Intent recognition loop active.")
        while True:
            text = await self.audio_queue.get()
            try:
                doc = await self.nlp_engine.parse_intent_async(text)
                extracted = self.nlp_engine.extract_transaction_details(doc)
                print(f"[System] Parsed intent result: {extracted}")
            except Exception as e:
                print(f"[System] Parser error: {e}")
            finally:
                self.audio_queue.task_done()
