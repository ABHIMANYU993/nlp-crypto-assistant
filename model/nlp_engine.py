"""
Natural Language Processing intent recognition pipeline.
Uses SpaCy to interpret cryptocurrency transaction intents.
"""
import spacy
import asyncio
from model.patterns import add_custom_rules

class NLPPipeline:
    def __init__(self):
        self.nlp = None
        self.initialized = False

    async def initialize(self):
        loop = asyncio.get_event_loop()
        try:
            self.nlp = await loop.run_in_executor(
                None, spacy.load, "en_core_web_sm"
            )
            self.nlp = add_custom_rules(self.nlp)
            self.initialized = True
            print("[NLP] SpaCy engine and custom rules loaded.")
        except Exception as e:
            print(f"[NLP] Failed to load SpaCy engine: {e}")
            raise e

    async def parse_intent_async(self, text: str):
        if not self.initialized:
            raise RuntimeError("NLP Engine is not initialized.")
        loop = asyncio.get_event_loop()
        doc = await loop.run_in_executor(None, self.nlp, text)
        return doc

    def extract_transaction_details(self, doc):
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
        # Extract crypto type
        for ent in doc.ents:
            if ent.label_ == "CRYPTO":
                payload["crypto_type"] = ent.text.upper()
                
        # Extract transfer amounts using CARDINAL or MONEY entities
        for ent in doc.ents:
            if ent.label_ in ("CARDINAL", "MONEY"):
                try:
                    val = ent.text.replace(",", "")
                    payload["amount"] = float(val)
                except ValueError:
                    pass
                    
        # Fallback to search tokens for numerical characters
        if payload["amount"] is None:
            for token in doc:
                if token.like_num:
                    try:
                        payload["amount"] = float(token.text)
                        break
                    except ValueError:
                        pass
