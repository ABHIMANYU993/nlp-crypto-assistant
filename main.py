"""
End-to-End Orchestrator for NLP-Driven Cryptocurrency Assistant.
Coordinates voice-to-text queue and SpaCy NLP intent engine.
"""
import asyncio
import signal
import sys
from colorama import init, Fore, Style
from concurrent.futures import ThreadPoolExecutor
from front_end.audio_capture import AudioCaptureEngine
from model.nlp_engine import NLPPipeline
from back_end.db import DatabaseClient
from back_end.models import generate_transaction_payload

init(autoreset=True)

def log_system(msg):
    print(f"{Fore.CYAN}{Style.BRIGHT}[System]{Style.RESET_ALL} {msg}")

def log_audio(msg):
    print(f"{Fore.YELLOW}[Audio]{Style.RESET_ALL} {msg}")

def log_nlp(msg):
    print(f"{Fore.MAGENTA}[NLP]{Style.RESET_ALL} {msg}")

def log_db(msg):
    print(f"{Fore.GREEN}[Database]{Style.RESET_ALL} {msg}")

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
        loop = asyncio.get_running_loop()
        for sig in (signal.SIGINT, signal.SIGTERM):
            loop.add_signal_handler(sig, lambda: asyncio.create_task(self.shutdown()))

        try:
            log_system("Initializing NLP Crypto Assistant Engine...")
            await self.nlp_engine.initialize()
            
            log_audio("Calibrating microphone...")
            self.audio_engine.calibrate_microphone()
            
            self.db_connected = self.db_client.connect()
            if self.db_connected:
                self.db_client.enforce_immutability()
            else:
                log_system(f"{Fore.RED}Warning: Database connection failed. Running in dry-run offline mode.")
            
            producer = asyncio.create_task(self.voice_capture_loop())
            consumer = asyncio.create_task(self.intent_recognition_loop())
            
            log_system("Pipeline active and listening. Speak transaction commands.")
            await asyncio.gather(producer, consumer)
        except asyncio.CancelledError:
            pass
        except Exception as e:
            log_system(f"{Fore.RED}Critical loop error: {e}")
            await self.shutdown()

    async def voice_capture_loop(self):
        while self.running:
            try:
                audio = await self.audio_engine.capture_live_audio_async(self.executor)
                if audio:
                    text = await self.audio_engine.transcribe_audio_async(audio, self.executor)
                    if text.strip():
                        log_audio(f"Transcribed Input: '{text}'")
                        await self.audio_queue.put(text)
            except Exception as e:
                log_audio(f"{Fore.RED}Exception: {e}. Recovering...")
                await asyncio.sleep(1)

    async def intent_recognition_loop(self):
        while self.running:
            try:
                text = await self.audio_queue.get()
                log_nlp(f"Parsing intent for transcription: '{text}'")
                doc = await self.nlp_engine.parse_intent_async(text)
                extracted = self.nlp_engine.extract_transaction_details(doc)
                
                if extracted["intent"] == "TRANSFER":
                    log_nlp(f"Extracted: Recipient={extracted['recipient']}, Crypto={extracted['crypto_type']}, Amount={extracted['amount']}")
                    payload = generate_transaction_payload(
                        intent=extracted["intent"],
                        recipient=extracted["recipient"] or "UNKNOWN",
                        crypto_type=extracted["crypto_type"] or "UNKNOWN",
                        amount=extracted["amount"] or 0.0,
                        raw_text=extracted["raw_text"]
                    )
                    if self.db_connected:
                        success = self.db_client.insert_with_retry(payload)
                        log_db(f"Staged transaction: {payload['transaction_id']} (Status: {success})")
                    else:
                        log_db(f"Offline Dry-run Payload: {payload}")
                else:
                    log_nlp(f"Ignored non-financial command: '{text}'")
                self.audio_queue.task_done()
            except Exception as e:
                log_nlp(f"{Fore.RED}Exception: {e}")
                await asyncio.sleep(1)

    async def shutdown(self):
        log_system("Initiating graceful shutdown...")
        self.running = False
        
        tasks = [t for t in asyncio.all_tasks() if t is not asyncio.current_task()]
        for task in tasks:
            task.cancel()
            
        log_system(f"Cancelling {len(tasks)} active tasks...")
        await asyncio.gather(*tasks, return_exceptions=True)
        
        self.executor.shutdown(wait=False)
        if self.db_client.client:
            self.db_client.client.close()
            log_db("Database connection closed.")
            
        log_system("Shutdown complete. Exiting.")
        sys.exit(0)
