"""
Natural Language Processing intent recognition pipeline.
Uses SpaCy to interpret cryptocurrency transaction intents.
"""
import spacy
import asyncio

class NLPPipeline:
    def __init__(self):
        self.nlp = None
        self.initialized = False

    async def initialize(self):
        """
        Asynchronously loads the SpaCy model.
        """
        loop = asyncio.get_event_loop()
        try:
            self.nlp = await loop.run_in_executor(
                None, spacy.load, "en_core_web_sm"
            )
            self.initialized = True
            print("[NLP] SpaCy engine loaded successfully.")
        except Exception as e:
            print(f"[NLP] Failed to load SpaCy engine: {e}")
            raise e

    async def parse_intent_async(self, text: str):
        """
        Asynchronously parses raw text to determine transaction intent.
        """
        if not self.initialized:
            raise RuntimeError("NLP Engine is not initialized.")
            
        loop = asyncio.get_event_loop()
        doc = await loop.run_in_executor(None, self.nlp, text)
        return doc
