"""
End-to-End Orchestrator for NLP-Driven Cryptocurrency Assistant.
Coordinates voice-to-text queue and SpaCy NLP intent engine.
"""
import asyncio
import signal
import sys
from concurrent.futures import ThreadPoolExecutor
from front_end.audio_capture import AudioCaptureEngine
from model.nlp_engine import NLPPipeline
from back_end.db import DatabaseClient
from back_end.models import generate_transaction_payload

class CryptoAssistantOrchestrator:
    def __init__(self):
        self.audio_engine = AudioCaptureEngine()
        self.nlp_engine = NLPPipeline()
        self.db_client = DatabaseClient()
        self.audio_queue = asyncio.Queue()
        self.executor = ThreadPoolExecutor(max_workers=2)
        self.db_connected = False
        self.running = True

    async def start(self):
        # Register shutdown signals
        loop = asyncio.get_running_loop()
        for sig in (signal.SIGINT, signal.SIGTERM):
            loop.add_signal_handler(sig, lambda: asyncio.create_task(self.shutdown()))

        try:
            await self.nlp_engine.initialize()
            self.audio_engine.calibrate_microphone()
            
            self.db_connected = self.db_client.connect()
            if self.db_connected:
                self.db_client.enforce_immutability()
            else:
                print("[System] Warning: Database connection failed. Staging will run locally only.")
            
            producer = asyncio.create_task(self.voice_capture_loop())
            consumer = asyncio.create_task(self.intent_recognition_loop())
            
            await asyncio.gather(producer, consumer)
        except asyncio.CancelledError:
            pass
        except Exception as e:
            print(f"[System] Critical loop error: {e}")
            await self.shutdown()

    async def voice_capture_loop(self):
        print("[System] Voice capture loop active.")
        while self.running:
            try:
                audio = await self.audio_engine.capture_live_audio_async(self.executor)
                if audio:
                    text = await self.audio_engine.transcribe_audio_async(audio, self.executor)
                    if text.strip():
                        await self.audio_queue.put(text)
            except Exception as e:
                print(f"[System] Voice loop exception: {e}. Resuming...")
                await asyncio.sleep(1)

    async def intent_recognition_loop(self):
        print("[System] Intent recognition loop active.")
        while self.running:
            try:
                text = await self.audio_queue.get()
                doc = await self.nlp_engine.parse_intent_async(text)
                extracted = self.nlp_engine.extract_transaction_details(doc)
                
                if extracted["intent"] == "TRANSFER":
                    payload = generate_transaction_payload(
                        intent=extracted["intent"],
                        recipient=extracted["recipient"] or "UNKNOWN",
                        crypto_type=extracted["crypto_type"] or "UNKNOWN",
                        amount=extracted["amount"] or 0.0,
                        raw_text=extracted["raw_text"]
                    )
                    if self.db_connected:
                        success = self.db_client.insert_with_retry(payload)
                        print(f"[System] Staged transaction: {payload['transaction_id']} (Status: {success})")
                    else:
                        print(f"[System] Local dry-run payload: {payload}")
                else:
                    print(f"[System] Ignored non-transfer intent: {extracted['intent']}")
                self.audio_queue.task_done()
            except Exception as e:
                print(f"[System] Intent loop exception: {e}")
                await asyncio.sleep(1)

    async def shutdown(self):
        print("\n[System] Initiating graceful shutdown...")
        self.running = False
        
        # Cancel tasks
        tasks = [t for t in asyncio.all_tasks() if t is not asyncio.current_task()]
        for task in tasks:
            task.cancel()
            
        print(f"[System] Cancelling {len(tasks)} active tasks...")
        await asyncio.gather(*tasks, return_exceptions=True)
        
        self.executor.shutdown(wait=False)
        if self.db_client.client:
            self.db_client.client.close()
            print("[System] Database connection closed.")
            
        print("[System] Shutdown complete. Exiting.")
        sys.exit(0)
