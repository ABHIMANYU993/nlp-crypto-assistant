import unittest
import asyncio
from model.nlp_engine import NLPPipeline

class TestNLPExtraction(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pipeline = NLPPipeline()
        asyncio.run(cls.pipeline.initialize())

    def test_send_btc(self):
        doc = asyncio.run(self.pipeline.parse_intent_async("Send 2 BTC to Alice"))
        res = self.pipeline.extract_transaction_details(doc)
        self.assertEqual(res["intent"], "TRANSFER")
        self.assertEqual(res["crypto_type"], "BTC")
        self.assertEqual(res["amount"], 2.0)
        self.assertEqual(res["recipient"], "Alice")

    def test_transfer_eth(self):
        doc = asyncio.run(self.pipeline.parse_intent_async("transfer 0.5 ethereum to Bob"))
        res = self.pipeline.extract_transaction_details(doc)
        self.assertEqual(res["intent"], "TRANSFER")
        self.assertEqual(res["crypto_type"], "ETHEREUM")
        self.assertEqual(res["amount"], 0.5)
        self.assertEqual(res["recipient"], "Bob")

    def test_invalid_intent(self):
        doc = asyncio.run(self.pipeline.parse_intent_async("What is the price of Bitcoin"))
        res = self.pipeline.extract_transaction_details(doc)
        self.assertEqual(res["intent"], "UNKNOWN")

    def test_spelling_variants(self):
        doc = asyncio.run(self.pipeline.parse_intent_async("Send 1.25 SOLANA to Dave"))
        res = self.pipeline.extract_transaction_details(doc)
        self.assertEqual(res["intent"], "TRANSFER")
        self.assertEqual(res["crypto_type"], "SOLANA")
        self.assertEqual(res["amount"], 1.25)
        self.assertEqual(res["recipient"], "Dave")

    def test_numerical_fallback(self):
        doc = asyncio.run(self.pipeline.parse_intent_async("Give 5 ADA to Eve"))
        res = self.pipeline.extract_transaction_details(doc)
        self.assertEqual(res["intent"], "TRANSFER")
        self.assertEqual(res["crypto_type"], "ADA")
        self.assertEqual(res["amount"], 5.0)

if __name__ == "__main__":
    unittest.main()
