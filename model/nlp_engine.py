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

    def extract_transaction_details(self, doc):
        """
        Scans parsed SpaCy tokens to isolate transaction variables.
        """
        intent = "UNKNOWN"
        action_verbs = {"send", "transfer", "pay", "give", "wire", "deposit", "stage"}
        
        for token in doc:
            if token.lemma_.lower() in action_verbs:
                intent = "TRANSFER"
                break
                
        payload = {
            "intent": intent,
            "recipient": None,
            "crypto_type": None,
            "amount": None,
            "raw_text": doc.text
        }
        
        if intent == "TRANSFER":
            self._extract_entities(doc, payload)
            
        return payload

    def _extract_entities(self, doc, payload):
        """
        Entity matching base method to extract crypto, amount, and recipient.
        """
        # Debug parsing log to print matching details
        print(f"[NLP-Debug] Processing semantic extraction for: '{doc.text}'")
        for ent in doc.ents:
            print(f"[NLP-Debug] Identified entity: {ent.text} (Label: {ent.label_})")
            
    def print_pipeline_status(self):
        """
        Utility function to display active pipeline pipeline modules.
        """
        if not self.initialized:
            print("[NLP] Model is not loaded yet.")
            return
        print(f"[NLP] SpaCy Pipeline components: {self.nlp.pipe_names}")
